#!/usr/bin/env python3
"""Check the article's references, required disclosure and evidence-bound values.

This is an editorial consistency check, not mathematical or Lean verification.
It reads both the article and the saved calculation/source records.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import shutil
import tempfile

import sympy as sp


def check(root, proof_root=None):
    root = Path(root)
    proof_root = Path(proof_root) if proof_root else root / 'refs/NavierStokesAndEuler'
    article = root / 'article'
    required = ['exposition.md', 'CLAIMS.md', 'SOURCES.md', 'refs.bib',
                'figures/FIGURES.md']
    for name in required:
        assert (article / name).is_file(), f'missing_artifact: {name}'
    prose = (article / 'exposition.md').read_text()
    sources = (article / 'SOURCES.md').read_text()
    claims = (article / 'CLAIMS.md').read_text()
    figures = (article / 'figures/FIGURES.md').read_text()
    bib = (article / 'refs.bib').read_text()
    evidence = article / 'evidence'
    manifest = json.loads((evidence / 'MANIFEST.json').read_text())
    members = {item['path']: item for item in manifest['files']}
    actual_members = {str(p.relative_to(evidence)) for p in evidence.rglob('*')
                      if p.is_file() and p.name != 'MANIFEST.json'}
    assert members.keys() == actual_members, 'evidence_inventory'
    for name in ['README.md', 'verify/check_identities.py', 'verify/identities.json',
                 'verify/source_audit.py', 'verify/source-audit.json',
                 'verify/acceptance.json', 'verify/identities-negative.log',
                 'verify/source-audit-selftest.log', 'verify/environment.json',
                 'verify/lean-environment.log', 'verify/manuscript-versions.json',
                 'unforced/bridge.lean', 'unforced/bridge.log', 'unforced/bridge-check.json',
                 'unforced/package-audit.json', 'unforced/selfsimilar.json',
                 'mathdb/verification-records.json']:
        assert name in members, f'missing_evidence_record: {name}'
    for name, item in members.items():
        data = (evidence / name).read_bytes()
        assert len(data) == item['bytes'] and hashlib.sha256(data).hexdigest() == item['sha256'], \
            f'evidence_digest: {name}'
    for name in ['source-audit.json', 'identities.json']:
        assert (evidence / 'verify' / name).read_bytes() == (root / 'verify' / name).read_bytes(), \
            f'evidence_original_output: {name}'
    audit = json.loads((root / 'verify/source-audit.json').read_text())
    keys = re.findall(r'^@\w+\{([^,]+),', bib, re.M)
    assert len(keys) == len(set(keys)), 'duplicate_bibliography_key'
    citations = set(re.findall(r'@([A-Za-z][A-Za-z0-9]*)', prose))
    assert citations <= set(keys), f'unknown_citation: {citations - set(keys)}'
    assert set(keys) <= citations, f'uncited_bibliography_entry: {set(keys) - citations}'
    for key in citations:
        assert key in sources, f'missing_source_locator: {key}'
        assert key in claims, f'missing_claim_source: {key}'
    for target in re.findall(r'\burl\s*=\s*\{([^}]+)\}', bib):
        if not target.startswith(('https://', 'http://')):
            assert (article / target).is_file(), f'broken_bibliography_link: {target}'
    assert re.search(r'^author: "Yao Xu"$', prose, re.M), 'author_line'
    assert prose.rstrip().splitlines()[-1] == 'Prepared by Yao Xu with AI assistance.', \
        'final_disclosure'
    for p in article.rglob('*'):
        if p.is_file() and 'build' not in p.relative_to(article).parts and p.suffix in ('.md', '.bib', '.svg', '.py', '.js', '.html', '.lua', '.yaml', '.sh', '.json', '.log', '.lean', '.jsonl', '.diff'):
            data = p.read_text()
            assert not re.search(r'/Users/|/home/|file://|\bworkspace\b',
                                 data, re.I), f'private_context: {p.name}'
            for label, target in re.findall(r'\[([^\]]*)\]\(([^)]+)\)', data):
                if target.startswith(('https://', 'http://', '#')):
                    continue
                assert (p.parent / target.split('#')[0]).is_file(), \
                    f'broken_relative_link: {p.name}: {target}'
            for revision, relative, start, end in re.findall(
                    r'https://github\.com/openai/NavierStokesAndEuler/blob/'
                    r'([a-f0-9]{40})/([^\s)\}#]+)(?:#L(\d+)-L(\d+))?', data):
                assert revision == audit['commit'], f'fixed_source_revision: {relative}'
                source = proof_root / relative
                assert source.is_file(), f'fixed_source_link: {relative}'
                if end:
                    assert 1 <= int(start) <= int(end) <= len(source.read_text().splitlines()), \
                        f'fixed_source_anchor: {relative}'
    tags = [int(n) for n in re.findall(r'\\tag\{(\d+)\}', prose)]
    assert tags == list(range(1, len(tags) + 1)), 'equation_number_sequence'
    callouts = re.findall(r'\*\*Figure (\d+) ', prose)
    specs = re.findall(r'^## Figure (\d+):', figures, re.M)
    assert callouts == specs, 'figure_spec_correspondence'

    cone = next(c for c in audit['cones'] if c['root'] == 'NavierStokes.ComparatorSolution')
    flattened = ' '.join(prose.split())
    match = re.search(r'([\d,]+) project modules and ([\d,]+) lines', flattened)
    assert match, 'missing_audit_values'
    values = [int(s.replace(',', '')) for s in match.groups()]
    assert values == [cone['project_module_count'], cone['project_source_lines']], 'audit_values'
    commit = re.search(r'`([a-f0-9]{40})`', prose).group(1)
    assert commit == audit['commit'], 'formal_revision'
    identities = {item['name']: item['value'] for item in
                  json.loads((root / 'verify/identities.json').read_text())['checks']}
    patterns = {
        'core_volume_exponent': r'\\text\{core volume\}.*?\\tau\^\{([^}]+)\}',
        'core_energy_exponent': r'\\text\{core energy\}.*?\\tau\^\{([^}]+)\}',
        'radial_dissipation_exponent': r'\\int_\{\\mathrm\{core\}\}.*?\\tau\^\{([^}]+)\}',
    }
    for key, pattern in patterns.items():
        m = re.search(pattern, prose, re.S)
        assert m, f'missing_scale_expression: {key}'
        expression = re.sub(r'(?<=\d)(?=[A-Za-z])', '*', m.group(1))
        assert sp.simplify(sp.sympify(expression) - sp.sympify(identities[key])) == 0, \
            f'scale_expression: {key}'
    check_unforced_and_mathdb(evidence, flattened)
    return {'scope': 'editorial consistency only; no Lean execution',
            'citation_keys': len(citations), 'equations': len(tags),
            'figure_specs': len(specs), 'article_words': len(prose.split()),
            'evidence_package_files': len(members),
            'evidence_values': values, 'formal_revision': commit, 'passed': True}


def check_unforced_and_mathdb(evidence, flattened):
    """Values that Sections 11 and 12 take from the evidence package."""
    package = json.loads((evidence / 'unforced/package-audit.json').read_text())
    cone = package['solution_closure']
    match = re.search(r'through ([\d,]+) modules with ([\d,]+) lines', flattened)
    assert match, 'missing_package_values'
    assert [int(s.replace(',', '')) for s in match.groups()] == [cone['modules'], cone['lines']], 'package_values'
    assert not cone['forbidden_code_tokens'] and all(t['hypothesis'] for t in package['breakdown_theorems']), \
        'package_audit_result'
    assert f"revision `{package['commit']}`" in flattened, 'package_revision'
    bridge = json.loads((evidence / 'unforced/bridge-check.json').read_text())
    log = (evidence / 'unforced' / bridge['log']).read_text().splitlines()
    assert bridge['exit_status'] == 0 and len(log) == 4 and all(
        line.endswith('depends on axioms: [propext, Classical.choice, Quot.sound]') for line in log), 'bridge_log'
    assert bridge['control']['exit_status'] != 0 and 'error' in \
        (evidence / 'unforced' / bridge['control']['log']).read_text(), 'bridge_control'
    scales = {c['name']: c['value'] for c in json.loads((evidence / 'unforced/selfsimilar.json').read_text())['checks']}
    for name, tex in [('speed_exponent', r'\text{peak speed}\sim\tau^{-1/2}'),
                      ('core_energy_exponent', r'\text{core energy}\sim\tau^{1/2}'),
                      ('gradient_L2_norm_exponent', r'L^2(\mathbb R^3)}\sim\tau^{-1/4}')]:
        assert tex in flattened and '{' + scales[name] + '}' in tex, f'unforced_scale: {name}'
    records = json.loads((evidence / 'mathdb/verification-records.json').read_text())
    targets = {t['id']: t['sha256'] for t in
               json.loads((evidence / 'refs/mathdb-formalizations.json').read_text())}
    for proof in records['proofs']:
        v = proof['verification']
        assert v['outcome'] == 'verified' and v['evidence']['axiom_audit']['ok'], f"mathdb_outcome: {proof['alternative']}"
        assert targets[v['formalization_id']] == v['formalization_sha256'], f"mathdb_statement: {proof['alternative']}"
        assert f"`{proof['source_commit'][:8]}…`" in flattened, f"mathdb_revision: {proof['alternative']}"
        assert v['completed_at'][11:16] + ' UTC' in flattened, f"mathdb_time: {proof['alternative']}"
    assert records['problem_status']['status'] in flattened, 'mathdb_status'


def self_test(root):
    """Corrupt copied artifacts, and require the corresponding named failure."""
    mutations = [
        ('unknown_citation', lambda s: s + '\n[@MissingSource999]\n'),
        ('audit_values', lambda s: re.sub(r'([\d,]+)( project modules and)', r'1\2', s)),
        ('scale_expression: core_energy_exponent',
         lambda s: s.replace(r'\tau^{1/2-3h}', r'\tau^{1/2-2h}')),
        ('final_disclosure', lambda s: s.replace('Prepared by Yao Xu with AI assistance.', '')),
        ('package_values', lambda s: re.sub(r'(through [\d,]+ modules with )([\d,]+)', r'\g<1>1\2', s)),
        ('unforced_scale: gradient_L2_norm_exponent',
         lambda s: s.replace(r'L^2(\mathbb R^3)}\sim\tau^{-1/4}', r'L^2(\mathbb R^3)}\sim\tau^{-1/2}')),
        ('mathdb_time: C', lambda s: s.replace('11:01 UTC', '11:07 UTC')),
        ('evidence_digest: verify/identities.json', None),
        ('broken_bibliography_link: evidence/missing.md', None),
    ]
    for expected, mutate in mutations:
        # Keep all disposable copies inside the authorized directory.
        with tempfile.TemporaryDirectory(prefix='article-control-', dir=Path(root) / 'verify') as d:
            copy = Path(d)
            shutil.copytree(Path(root) / 'article', copy / 'article')
            (copy / 'verify').mkdir()
            for name in ['source-audit.json', 'identities.json']:
                shutil.copyfile(Path(root) / 'verify' / name, copy / 'verify' / name)
            p = copy / 'article/exposition.md'
            if mutate:
                p.write_text(mutate(p.read_text()))
            elif expected.startswith('evidence_digest'):
                record = copy / 'article/evidence/verify/identities.json'
                record.write_text(record.read_text() + '\n')
            else:
                bibliography = copy / 'article/refs.bib'
                bibliography.write_text(re.sub(
                    r'(url\s*=\s*\{)[^}]+(?=\})', r'\1evidence/missing.md',
                    bibliography.read_text(), count=1))
            try:
                check(copy, Path(root) / 'refs/NavierStokesAndEuler')
            except AssertionError as error:
                assert str(error).startswith(expected), (expected, str(error))
                print(f'PASS negative control: {expected}')
            else:
                raise AssertionError(f'negative_control_not_rejected: {expected}')
    with tempfile.TemporaryDirectory(prefix='article-control-', dir=Path(root) / 'verify') as d:
        copy = Path(d)
        shutil.copytree(Path(root) / 'article', copy / 'article')
        (copy / 'verify').mkdir()
        for name in ['source-audit.json', 'identities.json']:
            shutil.copyfile(Path(root) / 'verify' / name, copy / 'verify' / name)
        p = copy / 'article/SOURCES.md'
        p.write_text(p.read_text() + '\n[broken source anchor]('
                     'https://github.com/openai/NavierStokesAndEuler/blob/'
                     'f9e8bc5b38b6e212696e8a30e3e91517af887bbd/'
                     'NavierStokes/R3/PressureFlux.lean#L1-L99999)\n')
        try:
            check(copy, Path(root) / 'refs/NavierStokesAndEuler')
        except AssertionError as error:
            assert str(error).startswith('fixed_source_anchor'), str(error)
            print('PASS negative control: fixed_source_anchor')
        else:
            raise AssertionError('negative_control_not_rejected: fixed_source_anchor')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--self-test', action='store_true')
    args = parser.parse_args()
    if args.self_test:
        self_test(args.root)
    else:
        print(json.dumps(check(args.root), indent=2))
