"""Faithfulness and detached/offline baseline regressions; no UI results claimed."""

import copy
import json
import shutil
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest.mock import patch

from scripts import baseline, export_skill, generate, validate

ROOT=Path(__file__).resolve().parents[1]


class BaselineTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.root=Path(self.temp.name)/'repo'
        shutil.copytree(ROOT,self.root,ignore=shutil.ignore_patterns('.git','.venv','__pycache__','.agents'))

    def tearDown(self):self.temp.cleanup()

    def manifest(self,change):
        path=self.root/'rules/adaptation.json';data=validate.read_json(path);change(data)
        path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

    def test_every_actual_guideline_is_preserved_or_has_a_justified_persian_override(self):
        coverage,manifest,_=baseline.compile_baseline(self.root)
        independently_read=[]
        # Re-read source bullets independently of the generated coverage artifact.
        for d in manifest['documents']:
            prefix={'README.md':'README','command.md':'COMMAND','AGENTS.md':'AGENTS'}[d['source_document']]
            heading='';fence=False
            for number,line in enumerate((self.root/d['vendored_path']).read_text().splitlines(),1):
                if line.startswith('```'):fence=not fence
                if fence:continue
                if line.startswith('## '):heading=line[3:]
                if line.startswith('- ') and (d['source_document']!='README.md' or heading in baseline.README_SECTIONS):
                    independently_read.append(f'VWG-{prefix}-L{number:03}')
        self.assertEqual(set(independently_read),{r['source_id'] for r in coverage['occurrences']})
        overrides={o['id']:o for o in coverage['overrides']}
        for row in coverage['occurrences']:
            with self.subTest(source=row['source_id']):
                self.assertIn(row['disposition'],{'preserved','persian-override'})
                if row['disposition']=='persian-override':
                    self.assertTrue(row['override_ids'])
                    for key in row['override_ids']:
                        self.assertTrue(overrides[key]['reason'])
                        self.assertTrue(overrides[key]['replacement'])
                        self.assertEqual(overrides[key]['languages'],['fa'])
                else:self.assertEqual(row['override_ids'],[])

    def test_all_visual_animation_and_performance_sections_stay_original(self):
        coverage,_,_=baseline.compile_baseline(self.root)
        protected={'Design','Animations','Animation','Performance','Layout','Safe Areas & Layout','Dark Mode & Theming'}
        rows=[r for r in coverage['occurrences'] if r['section'] in protected]
        self.assertTrue(rows)
        self.assertTrue(all(r['disposition']=='preserved' for r in rows))

    def test_english_does_not_receive_a_persian_override(self):
        coverage,_,_=baseline.compile_baseline(self.root)
        for language in ['en','en-US','ar',None]:
            self.assertEqual(baseline.applicable_overrides(coverage,language),[])
        self.assertEqual(baseline.applicable_overrides(coverage,'fa-AF'),coverage['overrides'])
        self.assertEqual(baseline.applicable_overrides(coverage,'fa-DE'),coverage['overrides'])

    def test_changed_original_bytes_are_rejected(self):
        path=self.root/'upstream/vercel/command.md';path.write_bytes(path.read_bytes()+b'\n')
        with self.assertRaisesRegex(ValueError,'Upstream baseline hash mismatch'):
            baseline.compile_baseline(self.root)

    def test_manifest_cannot_repin_a_changed_original_without_recorded_lock(self):
        import hashlib
        path=self.root/'upstream/vercel/command.md';path.write_bytes(path.read_bytes()+b'\n')
        self.manifest(lambda m:next(d for d in m['documents'] if d['source_document']=='command.md').update(sha256=hashlib.sha256(path.read_bytes()).hexdigest()))
        with self.assertRaisesRegex(ValueError,'recorded lock'):baseline.compile_baseline(self.root)

    def test_original_document_cannot_be_omitted(self):
        self.manifest(lambda m:m['documents'].pop())
        with self.assertRaisesRegex(ValueError,'Incomplete baseline documents'):baseline.compile_baseline(self.root)

    def test_override_needs_an_existing_source_and_a_reason(self):
        self.manifest(lambda m:m['overrides'][0].update(reason=''))
        with self.assertRaisesRegex(ValueError,'justification'):baseline.compile_baseline(self.root)
        self.manifest(lambda m:m['overrides'][0].update(reason='Reason',source_ids=['VWG-COMMAND-L999']))
        with self.assertRaisesRegex(ValueError,'unknown upstream occurrence'):baseline.compile_baseline(self.root)

    def test_override_cannot_target_an_unrelated_design_rule(self):
        coverage,_,_=baseline.compile_baseline(self.root)
        rid=next(r['source_id'] for r in coverage['occurrences'] if r['section']=='Design')
        self.manifest(lambda m:m['overrides'][0].update(source_ids=[rid]))
        with self.assertRaisesRegex(ValueError,'Unrelated upstream section'):baseline.compile_baseline(self.root)

    def test_override_cannot_become_global(self):
        self.manifest(lambda m:m['overrides'][0].update(languages=['fa','en']))
        with self.assertRaisesRegex(ValueError,'Only Persian'):baseline.compile_baseline(self.root)

    def test_research_only_contracts_do_not_enter_runtime_catalog_or_examples(self):
        runtime,adaptation,_=baseline.runtime_catalog(self.root)
        decisions=validate.read_json(self.root/'rules/adaptation.json')['contracts']
        omitted={d['rule_id'] for d in decisions if d['disposition']=='research-only'}
        active={r['id'] for r in runtime['rules']}
        self.assertTrue(omitted);self.assertFalse(active & omitted)
        self.assertEqual(runtime['deferred'],[])
        index=(self.root/generate.PACKAGE/'references/examples.md').read_text()
        self.assertTrue(all(rid not in index for rid in omitted))
        self.assertEqual({d['rule_id'] for d in adaptation['contracts']},active)

    def test_unmapped_contract_cannot_silently_disappear(self):
        self.manifest(lambda m:m['contracts'].pop())
        with self.assertRaisesRegex(ValueError,'explicit disposition'):baseline.compile_baseline(self.root)

    def test_baseline_findings_need_no_pwig_contract(self):
        runtime,_,coverage=baseline.runtime_catalog(self.root)
        row=next(r for r in coverage['occurrences'] if r['section']=='Animation')
        finding=validate.read_json(self.root/'examples/findings/statuses.json')[0]
        finding.update(rule_id=row['source_id'],level=row['level'],basis=row['basis'])
        checker=validate.validator(validate.read_json(self.root/'schemas/finding.schema.json'))
        validate.validate_finding(finding,baseline.finding_registry(runtime,coverage),runtime['catalog_version'],checker)

    def test_detached_coverage_cannot_omit_a_source_occurrence(self):
        package=self.root/generate.PACKAGE
        path=package/'assets/upstream-coverage.json';data=validate.read_json(path);data['occurrences'].pop();path.write_text(json.dumps(data))
        with self.assertRaisesRegex(ValueError,'Bundled upstream coverage mismatch'):validate.validate_package(package)

    def test_export_contains_every_original_with_verified_hash_without_network(self):
        import hashlib
        output=Path(self.temp.name)/'review.zip'
        with patch('socket.socket',side_effect=AssertionError('Offline only')):
            export_skill.export_skill(output,self.root)
            with zipfile.ZipFile(output) as archive:
                for d in validate.read_json(self.root/'rules/adaptation.json')['documents']:
                    name=generate.PACKAGE.name+'/'+d['package_path']
                    self.assertEqual(hashlib.sha256(archive.read(name)).hexdigest(),d['sha256'])

    def test_detached_upstream_license_is_not_rewritten(self):
        package=self.root/generate.PACKAGE
        notice=package/'LICENSES/vercel-web-interface-guidelines-MIT.txt'
        notice.write_bytes(notice.read_bytes()+b'Edited\n')
        with self.assertRaisesRegex(ValueError,'Upstream MIT notice changed'):
            validate.validate_package(package)
