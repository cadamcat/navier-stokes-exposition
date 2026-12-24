#!/usr/bin/env python3
"""Lexical audit of the Lean package that accompanies the unforced blow-up preprint.

Reads a checkout of tristanbuckmaster/navier-stokes; nothing is compiled. It follows the project imports from
Solution.lean, searches code (comments and strings blanked) for proof shortcuts, lists the statement files with
their open `sorry` proofs, compares the definitions of Challenge.lean with the library's, records the
hypothesis of every breakdown theorem of Solution.lean, and searches the checkout for the certificate.
Usage: audit_package.py CHECKOUT > package-audit.json ; audit_package.py --self-test
"""
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'verify'))
from source_audit import code_only, findings  # the lexer of the first source audit

CERTIFICATE_HASH = '3f7a335b84b6c7631742cacc5343dfcd11cf72f5221ff79b2b9268790b4b22c5'
OWN = ('Breakdown', 'Challenge', 'Solution', 'CellLayer', 'Certificate', 'Coercive', 'Extended', 'Fractional')


def closure(root, module):
    todo, seen, external, hits = [module], {}, set(), []
    while todo:
        name = todo.pop()
        if name in seen:
            continue
        path = root / (name.replace('.', '/') + '.lean')
        if not path.is_file():
            if name.startswith(OWN):
                raise FileNotFoundError(path)
            external.add(name)
            continue
        source = path.read_text()
        seen[name] = len(source.splitlines())
        hits += [{'file': str(path.relative_to(root)), **h} for h in findings(source)]
        for line in code_only(source).splitlines():
            m = re.match(r'^\s*(?:public\s+)?import\s+(.+)$', line)
            if m:
                todo.extend(m[1].split())
    return {'root': module, 'modules': len(seen), 'lines': sum(seen.values()),
            'module_list_sha256': hashlib.sha256('\n'.join(sorted(seen)).encode()).hexdigest(),
            'external_imports': sorted(external), 'forbidden_code_tokens': hits}


def declarations(source):
    """Map each top-level def/abbrev/structure name to its whitespace-normalized text."""
    parts = re.split(r'(?m)^(?=(?:@\[|noncomputable |def |abbrev |structure |theorem |lemma |end|namespace |section|open |variable))',
                     code_only(source))
    out = {}
    for part in parts:
        m = re.match(r'(?:noncomputable )?(?:def|abbrev|structure)\s+(\S+)', part)
        if m:
            out[m[1]] = ' '.join(part.split())
    return out


def breakdown_theorems(source):
    """(name, hypothesis text, conclusion) of the theorems of Solution.lean that conclude a breakdown."""
    rows = []
    for m in re.finditer(r'(?ms)^theorem\s+(\S+)(.*?):=', code_only(source)):
        text = ' '.join(m[2].split())
        depth, cut = 0, None
        for i, c in enumerate(text):
            depth += c in '([{'
            depth -= c in ')]}'
            if c == ':' and depth == 0:
                cut = i
                break
        conclusion = text[cut + 1:].strip()
        if 'Breakdown' in conclusion:
            h = re.search(r'\(h : ([^()]*(?:\([^()]*\)[^()]*)*)\)\s*$', text[:cut].strip())
            rows.append({'theorem': m[1], 'hypothesis': h[1] if h else None, 'conclusion': conclusion})
    return rows


def report(checkout):
    root = checkout / 'lean'
    commit = subprocess.check_output(['git', '-C', str(checkout), 'rev-parse', 'HEAD'], text=True).strip()
    files = subprocess.check_output(['git', '-C', str(checkout), 'ls-files'], text=True).split('\n')[:-1]
    challenge = declarations((root / 'Challenge.lean').read_text())
    library = {}
    for p in sorted((root / 'Breakdown').rglob('*.lean')):
        for name, text in declarations(p.read_text()).items():
            if name in challenge:
                library.setdefault(name, []).append((str(p.relative_to(root)), text == challenge[name]))
    suffixes = {}
    for f in files:
        suffixes[Path(f).suffix or f] = suffixes.get(Path(f).suffix or f, 0) + 1
    holders = [f for f in files if CERTIFICATE_HASH.encode() in (checkout / f).read_bytes()]
    paper = checkout / 'paper/finite-time-blow-up-navier-stokes.pdf'
    return {
        'scope': 'lexical reading of the published sources; not compiled, no axiom list printed by us',
        'commit': commit,
        'paper_sha256': hashlib.sha256(paper.read_bytes()).hexdigest(),
        'toolchain': (root / 'lean-toolchain').read_text().strip(),
        'mathlib': re.search(r'rev = "([0-9a-f]{40})"', (root / 'lakefile.toml').read_text())[1],
        'solution_closure': closure(root, 'Solution'),
        'all_lean_files': {'files': sum(f.endswith('.lean') for f in files),
                           'lines': sum(len((checkout / f).read_text().splitlines()) for f in files if f.endswith('.lean'))},
        'statement_files_open_proofs': {p.name: sum(h['token'] == 'sorry' for h in findings(p.read_text()))
                                        for p in sorted(root.glob('*.lean')) if p.name != 'Solution.lean'},
        'challenge_definitions': {name: library.get(name, []) for name in challenge},
        'breakdown_theorems': breakdown_theorems((root / 'Solution.lean').read_text()),
        'published_file_types': dict(sorted(suffixes.items())),
        'files_containing_certificate_hash_as_text': holders,
    }


def self_test():
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        (root / 'Solution.lean').write_text('import Breakdown.A\n-- sorry\n')
        (root / 'Breakdown').mkdir()
        (root / 'Breakdown/A.lean').write_text('theorem a : True := by sorry\n')
        assert [h['token'] for h in closure(root, 'Solution')['forbidden_code_tokens']] == ['sorry']
        (root / 'Breakdown/A.lean').write_text('import Breakdown.Missing\n')
        try:
            closure(root, 'Solution')
        except FileNotFoundError:
            pass
        else:
            raise AssertionError('missing module not detected')
    rows = breakdown_theorems('theorem t (h : P) : BreakdownOnSpace := x\ntheorem u : BreakdownOnSpace := x\n')
    assert [r['hypothesis'] for r in rows] == ['P', None], rows
    assert declarations('def A : Prop := x\n\ndef B : Prop := y\n') == {'A': 'def A : Prop := x', 'B': 'def B : Prop := y'}
    print('PASS sorry_in_closure_detected; missing_module_detected; unconditional_breakdown_theorem_detected; definitions_split')


if __name__ == '__main__':
    if sys.argv[1:] == ['--self-test']:
        self_test()
    else:
        r = report(Path(sys.argv[1]))
        print(json.dumps(r, ensure_ascii=False, indent=1))
        ok = not r['solution_closure']['forbidden_code_tokens'] and all(t['hypothesis'] for t in r['breakdown_theorems'])
        raise SystemExit(0 if ok else 1)
