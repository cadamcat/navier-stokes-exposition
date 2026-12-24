#!/usr/bin/env python3
"""Assemble UnforcedStatements.lean: definitions copied from two pinned checkouts, then bridge.lean.

The authors' definitions are read from their repository instead of being copied into this package.
Usage: make_bridge.py AUTHORS_CHECKOUT MATHDB_PROBLEMS_CHECKOUT > UnforcedStatements.lean
       add --control to state the authors' momentum equation at t = 0 as well (the check must then fail)
Check the result with Lean and Mathlib: lake env lean UnforcedStatements.lean
"""
import hashlib
from pathlib import Path
import subprocess
import sys

AUTHORS = 'ad53419de079eb8f95f60313473374624a348546'
MATHDB = 'a112aa3920fb2ca51721c59b0fb85732c340fe72'
MODULES = {'C': ('breakdown_R3', '98653b0c7ef5ef47'), 'D': ('breakdown_periodic', '539ada7d7b4cb22d'),
           'A': ('existence_and_smoothness_R3', '2a465f99a22dd83f'),
           'B': ('existence_and_smoothness_periodic', '1b2451c7cad5adba')}


def at_commit(checkout, commit, path):
    return subprocess.check_output(['git', '-C', str(checkout), 'show', f'{commit}:{path}'], text=True)


def main(authors, mathdb, control):
    source = at_commit(authors, AUTHORS, 'lean/Challenge.lean')
    theirs = source[source.index('open scoped ContDiff'):source.index('def SimilarityResidual')].rstrip()
    if control:
        assert theirs.count('momentum : ∀ t > 0') == 1
        theirs = theirs.replace('momentum : ∀ t > 0', 'momentum : ∀ t ≥ 0')
    shared, targets = set(), []
    for letter, (name, target_hash) in MODULES.items():
        text = at_commit(mathdb, MATHDB, f'problems/315852/Sun_NavierStokes_navier_stokes_{name}_proof.lean')
        assert hashlib.sha256(text.encode()).hexdigest().startswith(target_hash), f'target_hash {letter}'
        shared.add(text[text.index('open ContDiff Set InnerProductSpace'):text.index('abbrev Target')].rstrip())
        targets.append(text[text.index('abbrev Target'):text.index('end Problem')].rstrip()
                       .replace('abbrev Target', f'abbrev Target{letter}'))
    assert len(shared) == 1, 'the four modules differ in their definitions'
    print('import Mathlib\n\nsection AuthorsDefinitions\n')
    print(theirs)
    print('\nend Breakdown\n\nend\n\nend AuthorsDefinitions\n\nsection MathDBStatements\n')
    print('set_option linter.unusedVariables false')
    print('local notation:max "ℝ^" n:max => EuclideanSpace ℝ (Fin n)\nlocal notation "ℝ³" => EuclideanSpace ℝ (Fin 3)\n')
    print(shared.pop())
    print('\n' + '\n\n'.join(targets))
    print('\nend Problem\n\nend MathDBStatements\n')
    print((Path(__file__).parent / 'bridge.lean').read_text(), end='')


if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if a != '--control']
    main(Path(args[0]), Path(args[1]), '--control' in sys.argv)
