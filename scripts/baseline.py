"""Offline, hash-verified Vercel inventory and narrowly scoped Persian overlay."""

import hashlib
import json
import re
from pathlib import Path

README_SECTIONS={'Interactions','Animations','Layout','Content','Forms','Performance','Design','Copywriting'}
PREFIX={'README.md':'README','command.md':'COMMAND','AGENTS.md':'AGENTS'}


def load(root,relative):
    return json.loads((root/relative).read_text(encoding='utf-8'))


def require(condition,message):
    if not condition:raise ValueError(message)


def inventory(data,document):
    """Read actual top-level guideline bullets; keep nested examples in their block."""
    lines=data.decode('utf-8').splitlines()
    section='';fenced=False;starts=[]
    for number,line in enumerate(lines,1):
        if line.startswith('```'):
            fenced=not fenced
            continue
        if fenced:continue
        heading=re.match(r'^#{2,3} (.+)$',line)
        if heading:section=heading[1]
        if line.startswith('- ') and (document!='README.md' or section in README_SECTIONS):
            starts.append((number,section))
    rows=[]
    for number,section in starts:
        end=number
        while end<len(lines) and (lines[end].startswith('  ') or not lines[end].strip()):end+=1
        text='\n'.join(lines[number-1:end]).rstrip()
        rows.append({'source_id':f'VWG-{PREFIX[document]}-L{number:03}',
          'source_document':document,'line':number,'section':section,'text':text})
    return rows


def compile_baseline(root,package=False):
    """Compile from vendored bytes and explicit decisions, never from a network."""
    manifest=load(root,'assets/adaptation.json' if package else 'rules/adaptation.json')
    catalog=load(root,'assets/rules.json' if package else 'rules/catalog.json')
    require(manifest['schema_version']=='1.0','Invalid adaptation version')
    require(manifest['version']==catalog['catalog_version'],'Adaptation/catalog version mismatch')
    require(len(manifest['documents'])==len(PREFIX),'Incomplete baseline documents')
    require({d['source_document'] for d in manifest['documents']}==set(PREFIX),'Incomplete baseline documents')
    rows=[];documents=[]
    for d in manifest['documents']:
        relative=d['package_path'] if package else d['vendored_path']
        path=root/relative
        require(root.resolve() in path.resolve().parents and not path.is_symlink(),'Baseline path escapes boundary')
        data=path.read_bytes()
        require(hashlib.sha256(data).hexdigest()==d['sha256'],'Upstream baseline hash mismatch: '+d['source_document'])
        if not package:
            lock=load(root,'docs/upstream-lock.json')
            original=next(a for a in lock['artifacts'] if a['repository']=='vercel-labs/web-interface-guidelines' and a['path']==d['source_document'])
            require((original['commit'],original['sha256'],original['local_snapshot'])==
                    (manifest['upstream_commit'],d['sha256'],d['vendored_path']),'Baseline differs from recorded lock')
        documents.append(d)
        rows.extend(inventory(data,d['source_document']))
    by_id={r['source_id']:r for r in rows}
    require(len(by_id)==len(rows),'Duplicate upstream occurrence')
    if not package:
        cross=load(root,'docs/upstream-crosswalk.json')
        require(set(by_id)=={r['source_id'] for r in cross['occurrences']},'Actual upstream inventory differs from research crosswalk')
        for old in cross['occurrences']:
            row=by_id[old['source_id']]
            require((row['source_document'],row['line'],row['section'])==(old['source_document'],old['line'],old['section']),
                    'Research locator disagrees with source')
    decisions=manifest['contracts']
    classified={d['rule_id']:d for d in decisions}
    require(len(classified)==len(decisions),'Duplicate contract disposition')
    if package:
        require(all(d['disposition']=='compatibility' for d in decisions),'Research-only contract leaked into runtime')
    require(set(classified)=={r['id'] for r in catalog['rules']},'Every contract needs an explicit disposition')
    for decision in decisions:
        require(decision['disposition'] in {'compatibility','research-only'} and bool(decision['reason'].strip()),'Invalid contract disposition')
    active={rid for rid,d in classified.items() if d['disposition']=='compatibility'}
    overrides={o['id']:o for o in manifest['overrides']}
    require(len(overrides)==len(manifest['overrides']),'Duplicate override ID')
    for o in overrides.values():
        require(o['source_ids'] and set(o['source_ids'])<=set(by_id),'Override references unknown upstream occurrence')
        require(o['rule_ids'] and set(o['rule_ids'])<=active,'Override must reference active compatibility contracts')
        require(all(o[k].strip() for k in ['scope','part','replacement','reason']),'Override needs scope, part, replacement and justification')
        require('Persian' in o['scope'],'Override must have a Persian scope')
        require(o['languages']==['fa'],'Only Persian language overrides are authorized')
        require(all(by_id[rid]['section'] in {'Copywriting','Content','Content & Accessibility','Typography','Content & Copy'}
                    for rid in o['source_ids']), 'Unrelated upstream section cannot be overridden')
    for row in rows:
        selected=[o['id'] for o in overrides.values() if row['source_id'] in o['source_ids']]
        row.update(disposition='persian-override' if selected else 'preserved',override_ids=selected)
        # Upstream MUST/NEVER are adopted project policy, never invented W3C requirements.
        mandatory=bool(re.match(r'- (?:MUST|NEVER):',row['text']))
        row.update(level='mandatory' if mandatory else 'recommendation',basis='project-policy' if mandatory else 'guidance')
    if package:
        require(hashlib.sha256((root/'LICENSES/vercel-web-interface-guidelines-MIT.txt').read_bytes()).hexdigest()
                ==manifest['license_sha256'], 'Upstream MIT notice changed (bundled copy)')
    return {'version':manifest['version'],'upstream_commit':manifest['upstream_commit'],'documents':documents,
            'overrides':manifest['overrides'],'occurrences':rows},manifest,active


def runtime_catalog(root):
    coverage,manifest,active=compile_baseline(root)
    catalog=load(root,'rules/catalog.json')
    catalog['rules']=[r for r in catalog['rules'] if r['id'] in active]
    catalog['deferred']=[]  # Research reservations never turn off the upstream baseline.
    runtime=dict(manifest)
    runtime['contracts']=[d for d in manifest['contracts'] if d['disposition']=='compatibility']
    return catalog,runtime,coverage


def finding_registry(catalog,coverage):
    registry={r['id']:r for r in catalog['rules']}
    registry.update({r['source_id']:{'id':r['source_id'],'level':r['level'],'basis':r['basis'],'profile_keys':[]} for r in coverage['occurrences']})
    return registry


def applicable_overrides(coverage, language):
    """Language scope is independent of country/region; other languages stay original."""
    base=language.split('-')[0].lower() if isinstance(language,str) else None
    return [o for o in coverage['overrides'] if base in o['languages']]
