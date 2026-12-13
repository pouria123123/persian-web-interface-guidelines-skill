"""Contract/packaging regressions; these are not a browser or accessibility audit engine."""

import copy
import json
import shutil
import tempfile
import unicodedata
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import generate, validate

ROOT = Path(__file__).resolve().parents[1]


class ContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog = validate.read_json(ROOT/'rules/catalog.json')
        cls.schemas = {name: validate.validator(validate.read_json(ROOT/f'schemas/{name}.schema.json')) for name in ['rule','locale-profile','finding','fixture']}
        cls.profile = validate.read_json(ROOT/'examples/profiles/persian-neutral.json')
        cls.findings = validate.read_json(ROOT/'examples/findings/statuses.json')
        cls.fixtures = validate.read_json(ROOT/'tests/fixtures/rules.json')

    def invalid(self, name, data):
        self.assertTrue(list(self.schemas[name].iter_errors(data)), 'Expected schema rejection')

    def test_schemas_and_repository_validate(self):
        result = validate.validate_repo(ROOT)
        self.assertEqual(result['rules'], len(self.catalog['rules']))
        self.assertEqual(result['fixtures'], sum(len(r['examples']) for r in self.catalog['rules']))
        self.assertEqual(result['schemas'], 4)

    def test_each_rule_has_three_review_cases(self):
        for rule in self.catalog['rules']:
            with self.subTest(rule=rule['id']):
                cases=[x for x in self.fixtures if x['rule_id']==rule['id']]
                self.assertEqual({x['kind'] for x in cases},{'correct','incorrect','valid-exception'})
                self.assertEqual(len(cases),3)

    def test_rule_typo_rejected(self):
        r=copy.deepcopy(self.catalog['rules'][0]); r['strenght']='mandatory'
        self.invalid('rule',r)

    def test_invalid_rule_identifiers_rejected(self):
        for rid in ['pwig-LANG-001','PWIG-LANG-1','PWIG-LANG-001-more','PWIG-001']:
            with self.subTest(id=rid):
                r=copy.deepcopy(self.catalog['rules'][0]);r['id']=rid
                self.invalid('rule',r)

    def test_mandatory_standard_needs_precise_contract(self):
        r=copy.deepcopy(self.catalog['rules'][0]);r['standard']=None
        self.invalid('rule',r)
        r=copy.deepcopy(self.catalog['rules'][0]);del r['standard']['criterion']
        self.invalid('rule',r)

    def test_editorial_preference_cannot_masquerade_as_mandatory(self):
        r=copy.deepcopy(self.catalog['rules'][0]);r['basis']='editorial';r['standard']=None
        self.invalid('rule',r)

    def test_preference_has_distinct_valid_contract(self):
        r=copy.deepcopy(self.catalog['rules'][0]);r.update(level='preference',basis='editorial',standard=None)
        self.schemas['rule'].validate(r)

    def test_implemented_standard_baseline_is_a_or_aa(self):
        for r in self.catalog['rules']:
            if r['standard']:
                self.assertIn(r['standard']['conformance_level'],['A','AA'])

    def test_profile_does_not_infer_region_calendar_or_currency(self):
        self.schemas['locale-profile'].validate(self.profile)
        for key in ['region','calendar','currency','numbering_system']:
            self.assertIsNone(self.profile[key]['value'])
            self.assertEqual(self.profile[key]['source'],'unresolved')

    def test_profile_accepts_independent_choices(self):
        p=validate.read_json(ROOT/'examples/profiles/independent-choices.json')
        self.schemas['locale-profile'].validate(p)
        self.assertEqual(p['language']['value'],'fa')
        self.assertEqual(p['direction']['value'],'ltr')
        self.assertEqual(p['numbering_system']['value'],'latn')

    def test_profile_unknown_keys_rejected(self):
        p=copy.deepcopy(self.profile);p['mandatory_font']='Example Font'
        self.invalid('locale-profile',p)

    def test_profile_resolved_and_unresolved_provenance(self):
        p=copy.deepcopy(self.profile);p['region']={'value':'IR','source':'unresolved'}
        self.invalid('locale-profile',p)
        p['region']={'value':None,'source':'explicit'}
        self.invalid('locale-profile',p)

    def test_currency_shape_checks_structure_without_inventing_conversion(self):
        p=copy.deepcopy(self.profile)
        p['currency']={'value':{'code':'IRR','display_unit':None,'scale':0,'fraction_digits':0,'rounding':'Product-defined exact rounding'},'source':'explicit'}
        self.schemas['locale-profile'].validate(p)
        p['currency']['value']['scale']=-1
        self.invalid('locale-profile',p)

    def test_all_finding_statuses_have_examples(self):
        self.assertEqual({f['status'] for f in self.findings},{'fail','pass','not-applicable','not-tested','needs-review'})
        for f in self.findings:self.schemas['finding'].validate(f)

    def test_failure_needs_evidence_and_confidence(self):
        f=copy.deepcopy(self.findings[0]);f['evidence']['method']='none'
        self.invalid('finding',f)
        f=copy.deepcopy(self.findings[0]);f['confidence']='low'
        self.invalid('finding',f)

    def test_pass_requires_evidence(self):
        f=copy.deepcopy(self.findings[1]);f['evidence']['method']='none'
        self.invalid('finding',f)

    def test_not_tested_cannot_claim_verified_failure(self):
        f=copy.deepcopy(self.findings[3]);f['severity']='high';f['confidence']='high'
        self.invalid('finding',f)

    def test_finding_location_is_one_based(self):
        f=copy.deepcopy(self.findings[0]);f['evidence']['location']['line']=0
        self.invalid('finding',f)

    def test_unknown_or_deferred_rule_cannot_get_finding(self):
        f=copy.deepcopy(self.findings[0]);f['rule_id']=next(x['id'] for x in self.catalog['deferred'] if x['status']=='deferred')
        with self.assertRaisesRegex(ValueError,'unimplemented rule'):
            validate.validate_finding(f,{r['id']:r for r in self.catalog['rules']},self.catalog['catalog_version'],self.schemas['finding'])

    def test_finding_strength_and_version_match_rule(self):
        for key,value in [('level','recommendation'),('catalog_version','0.2.0')]:
            with self.subTest(field=key):
                f=copy.deepcopy(self.findings[0]);f[key]=value
                with self.assertRaisesRegex(ValueError,'contract/version mismatch'):
                    validate.validate_finding(f,{r['id']:r for r in self.catalog['rules']},self.catalog['catalog_version'],self.schemas['finding'])

    def test_custom_widget_exception_preserves_uncertainty(self):
        f=next(x for x in self.fixtures if x['id']=='PWIG-CONTENT-020-valid-exception')
        self.assertEqual(f['expected_status'],'needs-review')
        self.assertEqual(f['verification'],'manual-review')

    def test_unicode_normalization_is_not_language_folding(self):
        self.assertEqual(unicodedata.normalize('NFC','يك'),'يك')
        self.assertNotEqual(unicodedata.normalize('NFC','يك'),'یک')

    def test_half_space_round_trip_and_distinct_controls(self):
        sample='می\u200cروم'
        self.assertEqual(sample.encode('utf-8').decode('utf-8'),sample)
        self.assertEqual(unicodedata.normalize('NFC',sample),sample)
        self.assertEqual(len({ord(c) for c in '\u200c\u200d\u200b\u00a0\u2060'}),5)


class RepositoryRegressions(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.root=Path(self.temp.name)/'repo'
        shutil.copytree(ROOT,self.root,ignore=shutil.ignore_patterns('.git','.venv','__pycache__'))

    def tearDown(self):
        self.temp.cleanup()

    def edit_json(self,path,mutate):
        p=self.root/path;data=validate.read_json(p);mutate(data)
        p.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

    def test_generation_is_deterministic(self):
        before=generate.outputs(self.root)
        generate.generate(self.root)
        self.assertEqual(before,generate.outputs(self.root))
        self.assertEqual(generate.generate(self.root,check=True),[])

    def test_generated_drift_detected_without_rewriting(self):
        p=self.root/generate.PACKAGE/'references/universal.md'
        p.write_text(p.read_text()+'Unexpected change\n')
        observed=p.read_bytes()
        self.assertIn(str(p.relative_to(self.root)),generate.generate(self.root,check=True))
        self.assertEqual(observed,p.read_bytes())

    def test_catalog_change_requires_regeneration(self):
        self.edit_json('rules/catalog.json',lambda d:d['rules'][0].update(rationale='An updated rationale.'))
        self.assertTrue(generate.generate(self.root,check=True))
        generate.generate(self.root)
        validate.validate_repo(self.root)

    def test_duplicate_rule_id_rejected(self):
        self.edit_json('rules/catalog.json',lambda d:d['rules'].append(d['rules'][0]))
        with self.assertRaisesRegex(ValueError,'Duplicate or empty rule catalog'):validate.validate_repo(self.root)

    def test_research_id_cannot_be_dropped(self):
        self.edit_json('rules/catalog.json',lambda d:d['deferred'].pop())
        with self.assertRaisesRegex(ValueError,'removed or recycled'):validate.validate_repo(self.root)

    def test_unknown_source_rejected(self):
        self.edit_json('rules/catalog.json',lambda d:d['rules'][0]['sources'][0].update(key='INVENTED'))
        with self.assertRaisesRegex(ValueError,'Unknown source key'):validate.validate_repo(self.root)

    def test_missing_translation_rejected(self):
        self.edit_json('rules/translations.fa.json',lambda d:d['rules'].pop(next(iter(d['rules']))))
        with self.assertRaisesRegex(ValueError,'Translation coverage/version mismatch'):validate.validate_repo(self.root)

    def test_missing_exception_fixture_rejected(self):
        self.edit_json('tests/fixtures/rules.json',lambda d:d.pop())
        with self.assertRaisesRegex(ValueError,'Missing fixture'):validate.validate_repo(self.root)

    def test_broken_local_reference_rejected(self):
        p=self.root/'README.md';p.write_text(p.read_text()+'\n[Missing](missing.md)\n')
        with self.assertRaisesRegex(ValueError,'missing link target'):validate.validate_links(self.root)

    def test_wrong_local_anchor_rejected(self):
        p=self.root/'README.md';p.write_text(p.read_text()+'\n[Missing](AGENTS.md#absent-anchor)\n')
        with self.assertRaisesRegex(ValueError,'missing anchor'):validate.validate_links(self.root)

    def test_standalone_package_needs_no_repository_or_network(self):
        package=Path(self.temp.name)/'isolated'/'persian-web-interface-guidelines'
        shutil.copytree(self.root/generate.PACKAGE,package)
        with patch('socket.socket',side_effect=AssertionError('Network access forbidden')):
            self.assertGreater(validate.validate_package(package),0)
            generate.outputs(self.root)

    def test_package_reference_cannot_escape_installation(self):
        p=self.root/generate.PACKAGE/'SKILL.md';p.write_text(p.read_text()+'\n[Outside](../../../../README.md)\n')
        with self.assertRaisesRegex(ValueError,'escapes boundary'):validate.validate_package(self.root/generate.PACKAGE)

    def test_skill_name_must_match_directory(self):
        p=self.root/generate.PACKAGE/'SKILL.md';p.write_text(p.read_text().replace('name: persian-web-interface-guidelines','name: different-skill',1))
        with self.assertRaisesRegex(ValueError,'parent directory'):validate.validate_frontmatter(p)

    def test_blank_description_rejected(self):
        p=self.root/generate.PACKAGE/'SKILL.md';text=p.read_text();start=text.index('description:');end=text.index('\n',start)
        p.write_text(text[:start]+'description: "   "'+text[end:])
        with self.assertRaisesRegex(ValueError,'description'):validate.validate_frontmatter(p)

    def test_duplicate_frontmatter_keys_rejected(self):
        p=self.root/generate.PACKAGE/'SKILL.md';p.write_text(p.read_text().replace('license: MIT','license: MIT\nlicense: MIT',1))
        with self.assertRaisesRegex(ValueError,'Duplicate key'):validate.validate_frontmatter(p)

    def test_duplicate_json_keys_rejected(self):
        p=self.root/'duplicate.json';p.write_text('{"id":1,"id":2}')
        with self.assertRaisesRegex(ValueError,'Duplicate key'):validate.read_json(p)

    def test_upstream_notice_is_not_rewritten(self):
        p=self.root/'LICENSES/vercel-web-interface-guidelines-MIT.txt';p.write_text(p.read_text()+'Changed notice\n')
        generate.generate(self.root)
        with self.assertRaisesRegex(ValueError,'Upstream MIT notice changed'):validate.validate_repo(self.root)


if __name__=='__main__':
    unittest.main()
