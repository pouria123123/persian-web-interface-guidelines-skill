#!/usr/bin/env python3
"""Validate schemas, contracts, fixtures, links, packaging and generated consistency offline."""

import hashlib
import json
import re
import sys
from datetime import date
from pathlib import Path
from urllib.parse import unquote

try:
    import yaml
    from jsonschema import Draft202012Validator, FormatChecker
except ImportError as exc:
    raise SystemExit('Install development dependencies: python -m pip install -r requirements-dev.txt') from exc

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.generate import PACKAGE, TOPICS, generate
from scripts.baseline import compile_baseline, finding_registry, runtime_catalog


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique_pairs(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, 'Duplicate key: ' + key)
        result[key] = value
    return result


def read_json(path):
    return json.loads(path.read_text(encoding='utf-8'), object_pairs_hook=unique_pairs)


class UniqueSafeLoader(yaml.SafeLoader):
    pass


def unique_yaml(loader, node):
    return unique_pairs((loader.construct_object(k), loader.construct_object(v)) for k, v in node.value)


UniqueSafeLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, unique_yaml)


def validate_frontmatter(path):
    content = path.read_text(encoding='utf-8')
    match = re.match(r'^---\n(.*?)\n---\n(.+)$', content, re.S)
    require(match is not None, f'{path}: frontmatter and body required')
    meta = yaml.load(match[1], Loader=UniqueSafeLoader)
    require(isinstance(meta, dict), 'Frontmatter must be a mapping')
    require(set(meta) <= {'name','description','license','compatibility','metadata','allowed-tools'}, 'Unsupported frontmatter field')
    name = meta.get('name')
    require(isinstance(name, str) and 1 <= len(name) <= 64 and re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', name), 'Invalid skill name')
    require(name == path.parent.name, 'Skill name must match parent directory')
    desc = meta.get('description')
    require(isinstance(desc, str) and 1 <= len(desc.strip()) <= 1024, 'Invalid skill description')
    if 'compatibility' in meta:
        require(isinstance(meta['compatibility'], str) and 1 <= len(meta['compatibility']) <= 500, 'Invalid compatibility')
    if 'metadata' in meta:
        require(isinstance(meta['metadata'],dict) and all(isinstance(k,str) and isinstance(v,str) for k,v in meta['metadata'].items()), 'Metadata must contain strings')
    for key in ['license','allowed-tools']:
        if key in meta:
            require(isinstance(meta[key],str) and bool(meta[key].strip()), f'Invalid {key}')
    require(len(content.splitlines()) < 500, 'Entrypoint exceeds the project line budget')
    require('[TODO:' not in content, 'Unfinished skill placeholder')
    return meta


def markdown_anchors(text):
    counts = {}
    anchors = set()
    fenced = False
    for line in text.splitlines():
        if line.startswith('```'):
            fenced = not fenced
        if not fenced and re.match(r'^#{1,6} ', line):
            label = re.sub(r'^#+\s+', '', line).strip().lower()
            slug = re.sub(r'[^\w -]', '', label).replace(' ', '-')
            n = counts.get(slug, 0)
            counts[slug] = n + 1
            anchors.add(slug + (f'-{n}' if n else ''))
    return anchors


def validate_links(base):
    count = 0
    for path in sorted(base.rglob('*.md')):
        if any(part in {'.git','.venv','__pycache__'} for part in path.relative_to(base).parts):
            continue
        text = path.read_text(encoding='utf-8')
        require(text.endswith('\n'), f'{path}: missing final newline')
        require(all(line == line.rstrip() for line in text.splitlines()), f'{path}: trailing whitespace')
        # Links in fenced code examples are literals, not dependencies.
        text = re.sub(r'^```[^\n]*\n.*?^```\s*$', '', text, flags=re.M | re.S)
        for raw in re.findall(r'(?<!!)\[[^\]]+\]\(([^\s]+)\)', text):
            if re.match(r'[A-Za-z][A-Za-z0-9+.-]*:', raw):
                continue
            target, _, fragment = unquote(raw).partition('#')
            dest = (path.parent / target).resolve() if target else path.resolve()
            require(base.resolve() in dest.parents, f'{path}: dependency escapes boundary: {raw}')
            require(dest.is_file(), f'{path}: missing link target: {raw}')
            if fragment and dest.suffix == '.md':
                require(fragment in markdown_anchors(dest.read_text(encoding='utf-8')), f'{path}: missing anchor: {raw}')
            count += 1
    return count


def validator(schema):
    Draft202012Validator.check_schema(schema)
    # All application schemas are self-contained; no resolver can fetch a remote $ref.
    require(not any(k in json.dumps(schema) for k in ['"$ref": "http', '"$dynamicRef": "http']), 'Remote schema references are prohibited')
    return Draft202012Validator(schema, format_checker=FormatChecker())


def validate_instance(checker, data, label):
    errors = sorted(checker.iter_errors(data), key=lambda e: str(list(e.absolute_path)))
    require(not errors, label + ': ' + '; '.join(str(list(e.absolute_path)) + ' ' + e.message for e in errors[:5]))


def validate_finding(finding, active, version, checker):
    validate_instance(checker, finding, 'Finding')
    require(finding['rule_id'] in active, 'Finding uses unimplemented rule')
    rule = active[finding['rule_id']]
    require((finding['level'], finding['basis'], finding['catalog_version']) ==
            (rule['level'], rule['basis'], version), 'Finding contract/version mismatch')
    if rule['level']=='preference' and finding['status']=='fail':
        require(finding['preference_context']['profile_key'] in rule['profile_keys'], 'Preference verdict needs a relevant selected profile')


def validate_package(package):
    meta = validate_frontmatter(package / 'SKILL.md')
    require(meta.get('license') == 'MIT', 'Package must identify MIT license')
    catalog = read_json(package / 'assets/rules.json')
    coverage, adaptation, _ = compile_baseline(package, package=True)
    require(read_json(package/'assets/upstream-coverage.json')==coverage, 'Bundled upstream coverage mismatch')
    require(meta.get('metadata',{}).get('version')==catalog['catalog_version'], 'Entrypoint/catalog version mismatch')
    checkers = {name: validator(read_json(package / f'assets/schemas/{name}.schema.json')) for name in ['rule','locale-profile','finding']}
    for rule in catalog['rules']:
        validate_instance(checkers['rule'], rule, rule['id'])
        reference = package / f'references/{rule["topic"]}.md'
        require(reference.is_file(), 'Missing topic reference: '+rule['topic'])
        require(re.search(r'^## '+re.escape(rule['id'])+r' — ', reference.read_text(encoding='utf-8'), re.M),
                'Contract missing from topic reference: '+rule['id'])
    validate_instance(checkers['locale-profile'], read_json(package / 'assets/profile-example.json'), 'Bundled profile')
    active = finding_registry(catalog,coverage)
    require(len({r['id'] for r in catalog['rules']})==len(catalog['rules']), 'Duplicate bundled rule ID')
    for finding in read_json(package / 'assets/finding-examples.json'):
        validate_finding(finding, active, catalog['catalog_version'], checkers['finding'])
    for notice, owner in [('MIT.txt','2026 pouria123123'),('vercel-web-interface-guidelines-MIT.txt','2025 Vercel Labs')]:
        text = (package / 'LICENSES' / notice).read_text(encoding='utf-8')
        require(owner in text and 'Permission is hereby granted' in text and 'THE SOFTWARE IS PROVIDED' in text, 'Incomplete license: '+notice)
    return validate_links(package)


def validate_repo(root=ROOT):
    schemas = {p.stem.split('.')[0]: validator(read_json(p)) for p in sorted((root / 'schemas').glob('*.schema.json'))}
    require(set(schemas) == {'rule','locale-profile','finding','fixture'}, 'Expected four schemas')
    require(set(schemas['rule'].schema['properties']['topic']['enum']) == set(TOPICS),
            'Schema/generator topic mismatch')
    catalog = read_json(root / 'rules/catalog.json')
    require(set(catalog) == {'schema_version','catalog_version','status','sources','rules','deferred'}, 'Unknown/missing catalog field')
    require(catalog['schema_version'] == '1.0' and catalog['status']=='local-development', 'Invalid catalog metadata')
    rules = catalog['rules']
    active = {r['id']: r for r in rules}
    require(bool(active) and len(active) == len(rules), 'Duplicate or empty rule catalog')
    for r in rules:
        validate_instance(schemas['rule'], r, r['id'])
        for source in r['sources']:
            require(source['key'] in catalog['sources'], 'Unknown source key')
        if r['basis'] == 'standard':
            require(any(s['relationship']=='normative' and s['key']=='WCAG22' for s in r['sources']), 'Missing normative evidence')
        require(set(r['profile_keys']) <= set(read_json(root/'schemas/locale-profile.schema.json')['properties']), 'Unknown profile key')
    for key, source in catalog['sources'].items():
        require(source['url'].startswith('https://'), 'Source must have primary HTTPS URL: '+key)
        date.fromisoformat(source['reviewed_on'])
        require(bool(source['maturity']), 'Missing source maturity')
    deferred = catalog['deferred']
    reserved = {x['id'] for x in deferred}
    require(len(reserved)==len(deferred) and not reserved.intersection(active), 'Duplicate reserved/implemented ID')
    cross = read_json(root/'docs/upstream-crosswalk.json')
    original = {x['id'] for x in cross['candidates']+cross['additional_candidates']}
    require(original <= reserved | set(active), 'A research ID was removed or recycled')
    source_ids = {x['source_id'] for x in cross['occurrences']}
    for r in rules:
        require(set(r['derived_from']) <= reserved | set(active), 'Unknown parent candidate')
        require(r['id'] not in r['derived_from'], 'Rule cannot derive from itself')
        require(r['id'] in original or bool(r['derived_from']), 'New rule needs provenance to research candidates')
        require(set(r['upstream']) <= source_ids, 'Unknown upstream occurrence')
    for x in deferred:
        require(set(x)=={'id','title','status','reason','implemented_refinements'}, 'Invalid reservation shape')
        require(x['status'] in {'deferred','excluded'} and x['title'] and x['reason'], 'Invalid reservation')
        require(re.fullmatch(r'PWIG-[A-Z0-9]+-[0-9]{3}',x['id']) is not None,'Invalid reserved ID')
        expected = {r['id'] for r in rules if x['id'] in r['derived_from']}
        require(set(x['implemented_refinements'])==expected, 'Refinement relationship mismatch')
    tr = read_json(root/'rules/translations.fa.json')
    require(tr['catalog_version']==catalog['catalog_version'] and set(tr['rules'])==set(active), 'Translation coverage/version mismatch')
    for rid, text in tr['rules'].items():
        require(set(text)=={'title','requirement'} and all(isinstance(s,str) and re.search(r'[\u0600-\u06ff]',s) for s in text.values()), 'Invalid Persian explanation: '+rid)
    fixtures = read_json(root/'tests/fixtures/rules.json')
    by_id = {x['id']: x for x in fixtures}
    require(len(by_id)==len(fixtures), 'Duplicate fixture ID')
    used = set()
    for x in fixtures:
        validate_instance(schemas['fixture'],x,x['id'])
        require(not re.search(r'[\u202a-\u202e\u2066-\u2069]', x['code']),
                'Escape directional formatting controls in fixture code: '+x['id'])
        require(x['rule_id'] in active, 'Fixture uses unimplemented rule')
        if x['kind']=='incorrect': require(x['expected_status']=='fail','Incorrect example must fail its stated contract')
        if x['kind']=='correct': require(x['expected_status']=='pass','Correct example must pass its stated contract')
        if x['kind']=='valid-exception': require(x['expected_status'] in {'pass','not-applicable','needs-review'},'Exception must not assert failure')
    for r in rules:
        for kind, fid in r['examples'].items():
            require(fid in by_id, 'Missing fixture '+fid)
            require(by_id[fid]['rule_id']==r['id'] and by_id[fid]['kind']==kind,'Fixture association mismatch')
            used.add(fid)
    require(used==set(by_id), 'Unreferenced fixture')
    profiles = list((root/'examples/profiles').glob('*.json'))
    for path in profiles: validate_instance(schemas['locale-profile'],read_json(path),str(path))
    runtime, _, coverage = runtime_catalog(root)
    findings = read_json(root/'examples/findings/statuses.json')
    for f in findings:
        validate_finding(f,finding_registry(runtime,coverage),catalog['catalog_version'],schemas['finding'])
    require(not generate(root,check=True), 'Generated-file drift; run python scripts/generate.py')
    package_links = validate_package(root/PACKAGE)
    links = validate_links(root)
    lock=read_json(root/'docs/upstream-lock.json')
    upstream_notice=(root/'LICENSES/vercel-web-interface-guidelines-MIT.txt').read_bytes()
    expected=next(a['sha256'] for a in lock['artifacts'] if a['path']=='LICENSE')
    require(hashlib.sha256(upstream_notice).hexdigest()==expected,'Upstream MIT notice changed')
    return {'rules':len(active),'runtime_compatibility_contracts':len(runtime['rules']),
            'upstream_occurrences':len(coverage['occurrences']),
            'upstream_preserved':sum(r['disposition']=='preserved' for r in coverage['occurrences']),
            'upstream_persian_overrides':sum(r['disposition']=='persian-override' for r in coverage['occurrences']),
            'fixtures':len(fixtures),'reserved_deferred_or_excluded':len(deferred),'schemas':len(schemas),'profiles':len(profiles),'finding_examples':len(findings),'local_links':links,'self_contained_package_links':package_links,'generated_artifacts':'consistent'}


def main():
    try:
        print(json.dumps(validate_repo(),indent=2))
    except (ValueError, KeyError, TypeError, OSError, yaml.YAMLError) as exc:
        print('Validation failed: '+str(exc),file=sys.stderr)
        return 1
    return 0


if __name__=='__main__':
    raise SystemExit(main())
