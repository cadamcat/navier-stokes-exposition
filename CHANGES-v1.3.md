# Changes in version 1.3

Version 1.3 of the article, 24 December 2026. Sections 1–10 keep their numbers. The film stays at version 1.2.

## New

- **Section 11, our Lean proof of MathDB's statements of C and D.** What the statements say, the bridge from OpenAI's theorems, the port to Lean 4.33.1 and Mathlib v4.33.1, the checks by us and by MathDB's verifier (23 December 2026), and what they do and do not establish.
- **Section 12, the claim without a force** (Levent Alpöge and Tristan Buckmaster, 20 November 2026). Its statement and three links; its relation to the four alternatives; discretely self-similar flows; the passage from a profile to a finite-energy solution, and from a numerical certificate to a profile; what was public on 24 December 2026 and what was not.
- **Equation (29)**, proved in Lean: the formal conclusions of that claim would give MathDB's statements of C and D and refute its statements of A and B. It is an implication and proves no breakdown.
- **Section 13**, the two claims side by side, and **Figure 6**, their chains of evidence.
- **Section 2**, a paragraph on the logic of the alternatives: a disproof of A proves C, and a disproof of B proves D.
- Evidence package, version 1.2.0: `unforced` (Lean statement bridge, source audit, exact calculations, with controls) and `mathdb` (selected fields of MathDB's verification records). The records of version 1.1.0 are unchanged.
- `./build.sh verify-unforced`; new values and controls in `verify/check_article.py`.

## Corrected or updated

- Summary, contribution and reading route: two claims instead of one. The statement that A and B “remain open in the sources reviewed” is replaced: they are not settled, and a preprint claims that both are false.
- Figure 1 and its caption: both claims are marked above the rows they address.
- Section 9.3: said that a port of the proof to MathDB's environment would need a separate record. That record now exists (Section 11). It also states that MathDB marks its statements as not reviewed by a person.
- Section 10.1: two rows of the evidence table, for our MathDB proofs and for the status pages.
- Section 10.3: the status paragraph moved to Section 14; the manuscript file and the Lean revision were checked again on 24 December 2026 and are unchanged.
- Section 14 (formerly 11): current status of C, D, A and B, of Clay's page and of MathDB's record, and the next steps.
- The label **Lean** now requires that we compiled the proposition. Formal theorems that we only read are **claimed**.
- Notation key: C and D are the breakdown alternatives, in which a smooth force is allowed and may be zero.
- CLAIMS.md, SOURCES.md, FIGURES.md, VERIFY.md, THIRD_PARTY.md, README.md and the bibliography follow these changes. The README's missing publication time of version 1.2.0 is filled in.
