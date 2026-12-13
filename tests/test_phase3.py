"""Staged contract, editorial-context, export and evaluation-protocol regressions."""

import copy
import hashlib
import json
import shutil
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest.mock import patch

from scripts import export_skill, generate, validate

ROOT=Path(__file__).resolve().parents[1]


class EditorialContextTests(unittest.TestCase):
    def setUp(self):
        self.catalog=validate.read_json(ROOT/'rules/catalog.json')
        self.active={r['id']:r for r in self.catalog['rules']}
        self.checker=validate.validator(validate.read_json(ROOT/'schemas/finding.schema.json'))
        self.finding=copy.deepcopy(validate.read_json(ROOT/'examples/findings/statuses.json')[0])
        self.finding.update(rule_id='PWIG-COPY-002',level='preference',basis='editorial')

    def test_preference_failure_requires_selected_profile(self):
        self.assertTrue(list(self.checker.iter_errors(self.finding)))

    def test_explicit_profile_deviation_can_be_reported(self):
        self.finding['preference_context']={'profile_key':'editorial','selected_value':'Per-language heading style','source':'explicit'}
        validate.validate_finding(self.finding,self.active,self.catalog['catalog_version'],self.checker)

    def test_irrelevant_profile_cannot_justify_editorial_failure(self):
        self.finding['preference_context']={'profile_key':'currency','selected_value':'Any','source':'explicit'}
        with self.assertRaisesRegex(ValueError,'relevant selected profile'):
            validate.validate_finding(self.finding,self.active,self.catalog['catalog_version'],self.checker)

    def test_uncertain_preference_can_remain_needs_review(self):
        self.finding.update(status='needs-review',confidence='low',severity='info')
        validate.validate_finding(self.finding,self.active,self.catalog['catalog_version'],self.checker)

    def test_original_since_versions_remain_stable(self):
        # A first-implementation version is historical, not rewritten on every catalog bump.
        self.assertEqual(self.active['PWIG-LANG-001']['since'],'0.1.0-dev')
        self.assertNotEqual(self.active['PWIG-LANG-001']['since'],self.catalog['catalog_version'])


class ArchiveTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.root=Path(self.temp.name)/'repo'
        shutil.copytree(ROOT,self.root,ignore=shutil.ignore_patterns('.git','.venv','__pycache__'))

    def tearDown(self):self.temp.cleanup()

    def test_export_uses_allowlist_and_never_copies_installed_dependencies(self):
        package=self.root/generate.PACKAGE
        for relative in ['.git/config','.venv/lib/secret.py','venv/token.txt','__pycache__/x.pyc','node_modules/pkg/index.js','assets/site-packages/private.py','.cache/session.txt']:
            p=package/relative;p.parent.mkdir(parents=True,exist_ok=True);p.write_text('must not export')
        output=Path(self.temp.name)/'review.zip'
        with patch('socket.socket',side_effect=AssertionError('No network during export')):
            names=export_skill.export_skill(output,self.root)
        with zipfile.ZipFile(output) as archive:
            self.assertEqual(sorted(names),sorted(archive.namelist()))
            self.assertTrue(any(x.endswith('/SKILL.md') for x in names))
            self.assertTrue(any(x.endswith('/LICENSES/MIT.txt') for x in names))
            self.assertFalse(any('must not export' in archive.read(x).decode('utf-8') for x in names))

    def test_exports_are_deterministic_in_the_same_environment(self):
        a=Path(self.temp.name)/'a.zip';b=Path(self.temp.name)/'b.zip'
        export_skill.export_skill(a,self.root);export_skill.export_skill(b,self.root)
        self.assertEqual(a.read_bytes(),b.read_bytes())

    def test_archive_cannot_be_written_inside_package(self):
        with self.assertRaisesRegex(ValueError,'outside the installed package'):
            export_skill.export_skill(self.root/generate.PACKAGE/'review.zip',self.root)

    def test_symlinked_allowlisted_file_is_rejected(self):
        p=self.root/generate.PACKAGE/'SKILL.md';data=p.read_bytes();p.unlink()
        target=Path(self.temp.name)/'skill-copy.md';target.write_bytes(data);p.symlink_to(target)
        with self.assertRaisesRegex(ValueError,'Unsafe or missing'):
            export_skill.export_skill(Path(self.temp.name)/'bad.zip',self.root)


class EvaluationProtocolTests(unittest.TestCase):
    def test_three_conditions_share_each_identical_task_file(self):
        plan=validate.read_json(ROOT/'evaluations/plan.json')
        self.assertEqual(set(plan['conditions']),{'no-design-skill','original-vercel-skill','persian-web-interface-guidelines'})
        self.assertEqual(plan['status'],'planned-not-run')
        self.assertEqual(plan['results'],[])
        for task in plan['tasks']:
            self.assertEqual(hashlib.sha256((ROOT/task['prompt_file']).read_bytes()).hexdigest(),task['sha256'])

    def test_unrun_template_has_no_fabricated_measurements(self):
        template=validate.read_json(ROOT/'evaluations/result-template.json')
        self.assertEqual(template['status'],'not-run')
        self.assertTrue(all(v is None for k,v in template.items() if k!='status'))


class MultilingualRegressionTests(unittest.TestCase):
    def setUp(self):
        self.schema=validate.validator(validate.read_json(ROOT/'schemas/locale-profile.schema.json'))
        self.profile=validate.read_json(ROOT/'examples/profiles/persian-neutral.json')

    def test_selected_non_iranian_choices_are_independent(self):
        profile=validate.read_json(ROOT/'examples/profiles/persian-independent.json')
        self.schema.validate(profile)
        self.assertEqual(profile['language']['value'],'fa')
        self.assertNotEqual(profile['region']['value'],'IR')
        self.assertNotEqual(profile['calendar']['value'],'persian')
        self.assertNotEqual(profile['currency']['value']['code'],'IRR')

    def test_custom_monetary_unit_does_not_invent_an_iso_code_or_conversion(self):
        self.profile['currency']={'value':{'code':None,'display_unit':'Product-defined unit',
            'scale':None,'fraction_digits':None,'rounding':None},'source':'explicit'}
        self.schema.validate(self.profile)
        # Structural acceptance does not verify a conversion, legal unit or precision policy.
        self.assertIsNone(self.profile['currency']['value']['scale'])

    def test_fixture_override_controls_must_be_visible_as_escapes(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp)/'repo'
            shutil.copytree(ROOT,root,ignore=shutil.ignore_patterns('.git','.venv','__pycache__'))
            path=root/'tests/fixtures/rules.json'
            fixtures=validate.read_json(path)
            fixtures[0]['code']+='\u202e'
            path.write_text(json.dumps(fixtures,ensure_ascii=False),encoding='utf-8')
            with self.assertRaisesRegex(ValueError,'Escape directional formatting controls'):
                validate.validate_repo(root)

    def test_detached_package_cannot_omit_an_implemented_contract(self):
        with tempfile.TemporaryDirectory() as temp:
            package=Path(temp)/generate.PACKAGE.name
            shutil.copytree(ROOT/generate.PACKAGE,package)
            rule=validate.read_json(package/'assets/rules.json')['rules'][-1]
            reference=package/f'references/{rule["topic"]}.md'
            text=reference.read_text(encoding='utf-8')
            reference.write_text(text.replace('## '+rule['id']+' — ', '## omitted — '),encoding='utf-8')
            with self.assertRaisesRegex(ValueError,'Contract missing from topic reference'):
                validate.validate_package(package)

    def test_schema_cannot_accept_a_topic_the_generator_does_not_render(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp)/'repo'
            shutil.copytree(ROOT,root,ignore=shutil.ignore_patterns('.git','.venv','__pycache__'))
            path=root/'schemas/rule.schema.json'
            schema=validate.read_json(path)
            schema['properties']['topic']['enum'].append('unrouted-topic')
            path.write_text(json.dumps(schema),encoding='utf-8')
            with self.assertRaisesRegex(ValueError,'Schema/generator topic mismatch'):
                validate.validate_repo(root)


if __name__=='__main__':unittest.main()
