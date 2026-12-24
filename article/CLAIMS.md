# Claim ledger

This ledger covers the mathematical assertions, formal correspondence and
status observations in the exposition. Section and equation locators refer to
the article. A row may cover several parts of one displayed calculation.

**proved** denotes accepted published mathematics or a complete elementary
argument given in the article. **claimed** denotes a source assertion without
independent mathematical refereeing established here. **computed** denotes the
specified exact calculation in the accompanying [evidence package, version 1.2.0](evidence/README.md). **Lean** denotes the identified formal statement,
compiled by us with the stated execution scope; a formal theorem that we read but did not
compile stays **claimed**. **heuristic** denotes an explanatory model.
Definitions, requirements and source records below are non-theorem entries;
they do not inherit a mathematical proof label merely by being cited.

All citation keys resolve in SOURCES.md and refs.bib. No result of the announced
constructions is credited to the exposition author.

## Problem and elementary framework

| ID | Article locator and assertion | Status | Source or argument; limit |
|---|---|---|---|
| P01 | Summary, §13: announcement on 8 September 2026, attributed to OpenAI, claiming C/D and attributing the written proof and Lean formalization to an internal AI system | Source record | Announcement2026; Manuscript2026 author line and Theorem 1.1. Institutional announcement, not acceptance. |
| P02 | Summary, §8: every positive viscosity; zero initial data; compact smooth positive-time force; compact pre-singular velocity/pressure; bounded energy; unbounded speed | claimed; corresponding formal endpoints Lean | Manuscript2026, Theorem 1.1. Endpoint formal record in L01–L03 below; not independently reconstructed analytically here. |
| P03 | §§1–2, (1): velocity, pressure, viscosity, force, incompressibility and initial condition | Definition / official requirement | Fefferman2006, (1)–(3). Density normalized to one. |
| P04 | §1, (2): material acceleration is the derivative along a particle path | proved | Chain rule, with the explicitly assumed smooth trajectory and velocity. |
| P05 | §1, (3): pressure Poisson identity | proved | Apply divergence to (1), commute smooth derivatives, use divergence zero. This identity alone does not prescribe far-field conditions. |
| P06 | §1: a smooth incompressible flow preserves material volumes | proved | For the smooth flow map, the derivative of its Jacobian determinant is divergence times that determinant, hence zero. This assertion concerns the interval on which a smooth flow map exists. |
| P07 | §1: the shrinking core is not a fixed material volume | Definition / interpretation | The construction's core is selected by similarity coordinates, not particle labels; Manuscript2026, §§2–3. No contradiction with P06. |
| P08 | §1, (4): a smooth function can be flat at a point without being locally zero or analytic | proved | Derivative/exponential-decay argument given immediately after (4). |
| P09 | §1, (5): energy differs from a pointwise speed bound | Definition and proved observation | Square integral definition; concentration calculation (13) supplies an explicit scale illustration. |
| P10 | §2: official A/B unforced universal existence, C/D existential forced nonexistence with bounded energy on the whole space in C and in the smooth periodic class in D, each for every positive viscosity | Official requirement | Fefferman2006, alternatives A–D; table is a transcription, not a new theorem. |
| P17 | §2: with zero force admissible, a disproof of A proves C, and a disproof of B proves D | proved | Negate the universal quantifiers of A and B; u(x,t)→c·u(x,ct), p→c²·p(x,ct) changes viscosity ν to cν and preserves admissibility, the energy bound up to a constant and periodicity. UnforcedChecks2026 checks the scaling on a polynomial instance. No converse from a nonzero force. |
| P11 | §2: any one alternative is accepted by the official formulation | Official requirement | Fefferman2006, paragraph before A–D. No award decision inferred. |
| P12 | §2, (6)–(7): all initial and force decay conditions, with point-independent constants | Official requirement | Fefferman2006, (4), (5), (8), (9); domain includes all nonnegative times. |
| P13 | §2: force need not be small, analytic or divergence-free | Source comparison | None is an added condition in official C/D. The witness must still meet P12. |
| P14 | §2: smooth competing solutions in C have a uniform energy bound but no imposed derivative/pressure decay | Official requirement | Fefferman2006, (6)–(7). Conditions on witnesses do not transfer to competitors. |
| P15 | §2: torus has unit periods; pressure is periodic; no whole-space energy requirement on the lift | Official requirement | Fefferman2006, (8)–(11), pressure erratum. A nonzero smooth periodic velocity has infinite whole-space square integral. |
| P16 | §2: an explicit singular branch needs comparison to exclude every global smooth competitor with bounded energy on the whole space, or in the periodic class on the torus | proved logical implication | Same-force/same-datum nonexistence is stronger than noncontinuation of a named branch absent uniqueness. Full comparison is C19, not supplied by this observation. |

## Classical results and scaling

| ID | Article locator and assertion | Status | Source or argument; limit |
|---|---|---|---|
| B01 | §3.1, (8): smooth compact-support or periodic energy identity | proved | Dot (1) with velocity, use divergence identities and integrate by parts. No unstated far-field assumption on arbitrary competitors. |
| B02 | §3.1: energy estimate alone does not give pointwise derivative control | proved observation | Distinct norms; scaling (11) and the explicit concentration powers show why the estimate has no such direct implication. |
| B03 | §3.2: global Leray–Hopf weak existence and energy inequality | proved, classical | Leray1934; Hopf1950; Fefferman2006 pp. 3–4. Full original Hopf proof not read. Applies in the usual finite-energy framework with admissible forcing. |
| B04 | §3.2: weak formulation transfers derivatives to test functions | Definition / proved integration by parts | Fefferman2006 pp. 3–4; article's quadratic-product explanation. |
| B05 | §3.2: global weak existence does not assert global smoothness or nonuniqueness for these particular forced data | Logical scope | B03 and the different solution classes; no new continuation or nonuniqueness result claimed. |
| B06 | §3.3: local smooth existence for admissible data; unforced global existence with small critical norm relative to viscosity | proved, classical | FujitaKato1964; Fefferman2006 p. 2; Miller2020 Theorem 1.8 gives sufficient smallness of the homogeneous H^(1/2) norm relative to ν. Arbitrary forcing is not covered by initial smallness alone. |
| B07 | §3.3: almost-two-dimensional data can give large-data global regularity for the unforced equation in specified classes | proved | Miller2020 (1.1), Theorem 1.9. Not all three-dimensional large data; identifier 1909.09125 is a regularity paper. |
| B08 | §3.4: suitable weak solutions, including the smooth-force class (6), have singular set of zero one-dimensional parabolic Hausdorff measure | proved | CKN1982; exact conclusion in Fefferman2006 p. 4. Does not exclude an isolated point. Original proof not reread. |
| B09 | §3.4, (9): unforced Euler breakdown in the H^s continuation class on R3, integer s≥3, requires divergent time integral of supremum vorticity | proved | BKM1984; ChenPavlovic2011 Theorem 1.1 and (1.4), pp. 1–2; Fefferman2006 p. 3. Class C([0,T];H^s)∩C^1([0,T];H^(s−1)) on intervals before breakdown; joint smoothness alone is insufficient. |
| B10 | §3.4: bounded strong L∞(0,T;L3(R3)) yields regularity for a finite-energy Leray–Hopf solution of the unforced NS Cauchy problem | proved | ESS2003 Theorem 1.3, p. 214; class (1.3)–(1.7), p. 212. No substitution of weak spatial L3, arbitrary distributional solutions or arbitrary force class. |
| B11 | §3.5: Tao's averaged equation has blowup while retaining energy cancellation | proved | Tao2016 abstract and §1; modified bilinear operator, not original convection. |
| B12 | §3.5: energy cancellation and broad size estimates alone cannot resolve the entire averaged class positively | proved implication | B11 provides a counterexample within that class. Does not prove blowup of original NS. |
| B13 | §3.5: Luo–Hou numerical evidence for a boundary Euler singularity | Source record / numerical evidence | LuoHou2014. No proof inferred from the simulation. |
| B14 | §3.5: Chen–Hou smooth finite-energy boundary Euler blowup with rigorous numerical stability bounds | proved, published account | ChenHou2025 Theorem 1; ChenHouII2025; detailed analysis ChenHouI2026 Theorem 2/§6. Full computer-assisted proof not reproduced. Part I's submitted status is retained in SOURCES.md. |
| B15 | §3.5: B14 is not positive-viscosity whole-space or torus NS blowup | Source comparison | Equation and domain of the cited theorem; cylinder wall and zero viscosity are material. |
| B23 | §3.5: separate announced unforced Euler breakdown from smooth compact data on R3 | claimed; source and execution records | Announcement2026; Lean2026 README, Euler/Solution.lean and formalization.yaml. Full build compiled Euler and printed its endpoint axiom lists; the separate axiom command, Comparator run and official-problem comparison cover Navier–Stokes. |
| B16 | §4, (10)–(11): whole-space PDE scaling, Lp exponent and energy exponent | proved; computed powers | Chain rule and Jacobian substitution over R3; Calculations2026 isotropic scaling checks. Not a fixed-period unit-cell norm formula. |
| B17 | §4: whole-space L3 is critical; the three-dimensional whole-space energy estimate is supercritical | Definition and proved scaling comparison | Formula (11), with norms over R3. No dynamic existence assertion follows from this classification. |
| B18 | §4, (12), Figure 2: sufficiently small symbolic h and leading anisotropic lengths/speed | claimed profile scales | Manuscript2026 §§2.1, 3.1; Lemma 4.8 p. 35 and Appendix A.2 (A.6) p. 129: Td=exp(Md)+10 and h<min{1/100,λ,exp(−Td)}, with further profile smallness choices. Figure 2 uses h=0.2 outside even h<1/6, for a heuristic drawing; no numerical h is asserted admissible. Comparison q≈τ only on a fixed central similarity sector. |
| B19 | §4, (13): core volume, energy and radial dissipation powers | computed exponents; claimed profile scales | Calculations2026: powers 3/2−h, 1/2−3h, −1/2−3h; Manuscript2026 §2.1 p. 4 and §3.5 p. 16 state these scales and h<1/6. Does not prove full-field energy. |
| B20 | §4: time integrability at this scale for h<1/6 | proved; computed; claimed profile application | Integrate τ^(−1/2−3h) near zero; equality h=1/6 is logarithmically divergent. Manuscript2026 §3.5 p. 16 states the threshold and uses h<1/100. |
| B21 | §4, (14): L3 norm and fifth-power spatial integral core exponents; critical space-time integral diverges at these scales | computed; proved scale comparison | Calculations2026: −4h/3 and −1−6h; integration of the latter power in time diverges. ESS2003 Theorem 1.2 pp. 213–214 gives the scale-critical condition. No unforced criterion is independently applied. |
| B22 | §4: angular Reynolds number grows, while radial diffusion and axial transport retain τ^(−1) rates | computed scaling; heuristic interpretation | Calculations2026 powers and (12), fixed viscosity. No inviscid approximation claimed. |

## Construction and finishing arguments

| ID | Article locator and assertion | Status | Source or argument; limit |
|---|---|---|---|
| C01 | §5, (15): defining force as residual makes the selected fields solve momentum | proved identity | Definition of the residual. It gives no regularity at the singular time. |
| C02 | §5: trial τ^(−a)V has generally singular residual terms | proved power calculation | Differentiate and expand the displayed ansatz; absent special cancellation. Not a general no-cancellation theorem. |
| C03 | §5: core, annular pulses and every-order correction are the architecture | claimed | Manuscript2026 §§2–3; map of proof obligations, not a completed proof here. |
| C04 | §5, (16): full nonlinear residual increment identity | proved; computed polynomial instances | Bilinear expansion of transport; Calculations2026. |
| C05 | §6.1: axisymmetric core, central inward spiral and axial outflow, other radial outflow and slight asymmetry | claimed profile description | Manuscript2026 §2.1 and Appendix B. Ideal reflected drawings are schematic. |
| C06 | §6.1: conserved angular momentum explains inward spin-up in the torque-free toy picture | heuristic with conditional conservation law | Manuscript2026 §2.1; actual viscous core includes angular momentum transport. |
| C07 | §6.1, (17): similarity coordinate definitions | Definition in source | Manuscript2026 §3.1. |
| C08 | §6.1, (18): coordinate Jacobian and positive implicit derivative | proved; computed | Differentiate (17); Calculations2026. Positivity on |η|<1 and the specified h range. The endpoint limits z→±∞ at η→±1 give unique inversion for every z at each τ>0. |
| C09 | §6.1: analytic-axis profiles, viscous exterior, five moments and stress cone must coexist | claimed | Manuscript2026 Theorem 4.6, Appendices A–C. Profile existence not checked by our symbolic script. |
| C10 | §6.2, (19): leading tangential residual represented by annular stress derivatives | claimed | Manuscript2026 §3.2/Theorem 4.6. Integrating (19) yields T_rθ=−r^(−2)∫_0^r s²R_θ ds and T_rz=−r^(−1)∫_0^r sR_z ds. Vanishing full radial moments ∫r²R_θ dr=∫rR_z dr=0 permit compact localization (proved identities, conditional on the residual representation). |
| C11 | §6.2, (20)–(21): zero-mean toy waves have nonzero positive covariance; toy cone inequality | proved | Average cosine and cosine squared; matrix sum and nonnegative coefficients. Not the actual admissible stress cone. |
| C12 | §6.2: actual two-direction realizability and profile shear repair with moments | claimed | Manuscript2026 Appendix C and stress construction. |
| C13 | §7.1: shear amplification, viscous decay and oscillatory stress matching | claimed | Manuscript2026 §§6–7; no pulse estimates derived here. |
| C14 | §7.1, (22): direct velocity cutoff breaks divergence in general; curl localization preserves it with a product term | proved; computed polynomial instances | Product rules and div curl=0; Calculations2026. |
| C15 | §7.1: auxiliary torus separates labels; averaging differs from physical evaluation | claimed construction / definition | Manuscript2026 §§6–7. Final equation is original NS, not Tao's averaged equation. |
| C16 | §7.2: axial diffusion is lower order by q^(2h); fixed residual smallness does not ensure all derivatives | claimed hierarchy; proved elementary obstruction | Manuscript2026 §5; differentiation of s^M sin(1/s) illustrates the second assertion. |
| C17 | §7.2, (23), Figure 4: four ordered corrections and stage orders in powers of ε=q^h; physical derivative exponent hσ_j−K_m with K_m independent of stage | claimed | Manuscript2026 §3.4 pp. 13–14, §8.6 p. 96, Proposition 9.6 pp. 107–108 and (9.18) p. 113. Pressure and full residual updated after every correction. Five moment equations preserve two integral constraints and cancel linear contributions to three defects (P,Jθ,Jz); nonlinear remainders remain. Every-order estimates not audited in full. |
| C18 | §7.2: smooth cutoff realization, with late corrections vanishing away from q=0, and every-derivative O(q^N) residual on stated sectors | claimed | Manuscript2026 Proposition 9.9 p. 114 and its domain. No assertion of global force flatness follows from this alone. |
| C19 | §8.1: localization, force jets and smooth compact positive-time extension | claimed | Manuscript2026 §§10.1–10.2, Lemmas 10.2–10.3. |
| C20 | §8.1: compact smooth force and zero data satisfy official witness decay | proved implication | Bound derivatives and polynomial weights on compact support; zero datum has zero derivatives/divergence. Conditional on C19's witness. |
| C21 | §8.1: analytic/locally zero force obstructs this particular structured mechanism | claimed, preprint | CIV2026 Theorem 1.1 (1.5)–(1.8), Remark 1.2(a)–(b), pp. 3–4. Suitable weak solution smooth on compact pre-singular subsets; anisotropic bounds on the angular mean through total radial/axial derivative order two; exact axisymmetry on a nonempty core at each time; force uniformly bounded in spatial C2 up to the candidate time, independently of the force's local pre-singular spatial analyticity. Not unrestricted regularity. |
| C27 | §8.1: the unforced claim's computed profile is not axisymmetric, so C21 does not concern it | Source comparison | AB2026 p. 4; CIV2026 Theorem 1.1 assumes exact axisymmetry on a nonempty core at each time. |
| C22 | §8.2: full energy and integrated dissipation bound | claimed | Manuscript2026 Lemma 10.4. B19 alone does not establish it. |
| C23 | §8.2: comparison with every smooth uniformly finite-energy competitor without derivative/pressure decay | claimed; formal finishing theorem Lean | Manuscript2026 §10.3, Lemma 10.5, pp. 121–123; Lean2026 whole-space uniqueness. Formal proof has a different intermediate pressure bound. |
| C24 | §8.2: compactness plus comparison excludes a global smooth competitor with bounded energy on the whole space | proved conditional argument | A continuous field is bounded on K×[0,1]; this contradicts the same field's asserted pre-singular unbounded speeds. |
| C26 | §8.2: viscosity-one fields and bounded-energy competitors rescale to any positive viscosity at the same singular time | proved conditional scaling | Manuscript2026 (10.22)–(10.23), p. 124; chain rule in (1) and spatial substitution in the energy integral. Witness existence remains claimed. |
| C25 | §8.3: shrinking, time shift, separated periodization and periodic comparison establish D | claimed; endpoint Lean | Manuscript2026 §10.5, Corollary 10.6 pp. 125–126; Lean2026 periodic endpoint. No compact whole-space support or whole-space finite energy for the lift. |

## Formal evidence, critique and remaining scope

| ID | Article locator and assertion | Status | Source or argument; limit |
|---|---|---|---|
| L01 | §9.1, (25): unconditional final C statement excluding global smooth solutions with bounded energy on the whole space, positive viscosity universally quantified | Lean | Lean2026 ComparatorR3Theorem lines 38–44; Rerun2026 build, axiom and two-kernel Comparator receipts at the pinned revision. |
| L02 | §9.1: unconditional D statement with periodic predicates | Lean, same scope | Lean2026 ComparatorTheorem lines 47–53; formalization.yaml. |
| L03 | §9.1: submission aliases and candidate obligations discharged in final proofs | Lean source comparison | ComparatorSolution lines 16–32, final bridge proof bodies. No hypothetical profile binder in the final types. |
| L04 | §9.2: dimension, derivatives, PDE, same datum, smoothness, energy and periodicity table | Source comparison | All fields read in pinned ComparatorDefinitions; full locators in SOURCES.md. Comparison not itself a formal equivalence proof. |
| L05 | §9.2: coordinate/tensor derivative bounds equivalent up to constants | proved | Finite-dimensional multilinear expansion in the coordinate basis; evaluate on unit basis vectors for the reverse direction. |
| L06 | §9.2: integer versus real decay order and energy factor do not alter intended conditions; formal strict energy bound matches Fefferman (7) | proved | Base≥1 and integer ceiling; absorb factor 1/2. Fefferman2006 (7) is already strict and has no factor 1/2. |
| L07 | §9.2: MemLp prevents real-integral default from masquerading as finite energy | Source/definition comparison | Explicit `.integrable` and integral fields read. Physical finite energy and smoothness imply the stated MemLp condition. |
| L08 | §9.2: ordinary ambient smooth competitor satisfies within-domain formal smoothness | proved direction / source comparison | Restriction to the closed future domain. General converse extension theorem not reproved or needed for this exclusion direction. |
| L09 | §9.2: no missing official clause found on the stated reading | Bounded assessment | P10–P15 and L04–L08; not library-wide or human-expert certification. |
| L10 | §9.3: MathDB targets C,D,A,B; eleven predicate bodies match; no statement of the failure of A or B; statements marked as not reviewed by a person; the problem folder also holds two further copies of A and B | computed source comparison; source record | MathDBTargets2026 records, statement files and README; FormalConjectures2026; Calculations2026 source audit; hashes and source copies compared. Not four proofs. problem.toml at a112aa39 lists six tasks: the four statements of the record and two copies of A and B with the same definitions and statement plus two auxiliary lemmas; (29) was checked against the four only. |
| L11 | §9.3: MathDB and OpenAI's development use different Lean and Mathlib versions | Source record | MathDB target manifests versus proof pins. The port is M02. |
| L12 | §10.1: 609 modules/382,514 lines and no prohibited tokens in project submission closure | computed lexical audit | Calculations2026 enumerated import closure. External library bodies and elaborated axiom dependencies are outside scope. |
| L13 | Summary, §10.1: own source build at the pinned revision, with Mathlib compiled files from its binary cache; 11,424 jobs, 103 minutes 23.528 seconds wall time, exit 0 | Execution record; endpoints Lean | Rerun2026 commit.txt, toolchain.txt, runner.sh, runner.log, cache.log, build.log and build.exit. Rented cloud Linux VM, 8 vCPUs, 50 GB RAM, 9 November 2026. |
| L14 | §10.1, (26): the authors' formalization record lists both endpoints with zero sorry and the three standard axioms, and calls its review self-assessed | Source record (authors' metadata) | Lean2026 `formalization.yaml` at the pinned revision. Rerun2026 supplies separate execution receipts agreeing with these axiom lists. |
| L15 | §10.1: older independent records are not execution evidence for changed later sources | Source record / logical scope | Earlier repositories listed in SOURCES.md; source revision identity differs. No inference from unchanged endpoint names alone. |
| L16 | §10.2: inverse bound uses m+4 in manuscript and word length+5 in Lean | Source comparison, independently confirmed | BCH2026 Example 3.1; Manuscript2026 (8.19); Lean2026 inverse locator. Does not prove the sharper bound false. |
| L17 | §10.2, (27)–(28): pressure-flux expressions differ, and the formal estimate is used | Source comparison, independently confirmed | BCH2026 Example 3.3; Manuscript2026 (10.19); Lean2026 PressureFlux and WholeSpaceUniqueness. No implication between bounds asserted. |
| L18 | §10.2: differences do not themselves refute C/D or identify forbidden endpoint axioms | Logical scope | L16–L17 concern intermediate proofs; L14 and L25 report endpoint axioms. Not an independent proof of all analytic assertions in either source. |
| L19 | §10.3: Lei–Ren I/II give mathematical engagement, II posted 4 November | Source record | LeiRenI2026 and LeiRenII2026 abstracts/scope; not a full refereeing certificate. |
| L29 | §10.3: on 24 December 2026 the publisher's PDF had the same SHA-256 and the pinned Lean revision was the head of OpenAI's repository | Dated source record | Manuscript2026 hash recomputed; Lean2026 repository head queried. |
| L20 | §10.3: two recovered manuscript editions, later historical attribution expanded to named amplification predecessors and forced Leray–Hopf nonuniqueness | computed archival/source comparison | Calculations2026 manuscript-version record; Manuscript2026 §1.1 pp. 2–3 names Córdoba, Martínez-Zoroa, Zheng, Albritton, Brué and Colombo; archived bytes decoded before comparison. No claim of exhaustive capture or harmlessness of every edit. |
| L21 | Summary, §§10.1, 14: on 24 December 2026 Clay says Active; MathDB says “CLAIMED SOLVED - unverified” and counts two unconfirmed claims | Dated source records | ClayStatus2026 and MathDB2026, with selected fields in evidence/mathdb/verification-records.json. Status labels, not assessments by this article. |
| L22 | Summary, §14: no completed independent referee report or Clay recognition of either claim in the records cited | Bounded finding | Sources and reception records enumerated in SOURCES.md. A search cannot establish absence of every possible review. |
| L23 | Summary, §§2, 11.5, 13, 14: forced C/D do not settle unforced A/B | proved quantifier comparison; A and B not settled in cited records | A/B fix f=0; C/D choose f. No claim that every nonzero force causes breakdown. |
| L24 | §14: typicality, general perturbation stability and weak-continuation uniqueness are not supplied by the existential endpoints | Logical scope | Final theorem types, Manuscript2026 Theorem 1.1 and AB2026 Theorem 1.1. The preprint claims stability up to finitely many directions (p. 3); no other result about these questions is claimed. |
| L25 | Summary, §10.1, (26): our own axiom check prints exactly propext, Classical.choice and Quot.sound for each endpoint, exit 0 | Execution record; endpoints Lean | Rerun2026 runner.sh imports NavierStokes.ComparatorSolution; axioms.log and axioms.exit. |
| L26 | Summary, §10.1: Comparator compares challenge and solution statements; nanoda and Lean default kernels accept, exit 0 | Execution record; endpoints Lean | Rerun2026 comparator.log and comparator.exit; repository configuration ComparatorChallenges/NavierStokes.json. Recorded tool versions and invocation boundary in evidence/README.md. |
| L27 | §10.1: four build sorry warnings, two Navier–Stokes and two Euler, are challenge placeholders outside the solution imports | Execution record and computed source audit | Rerun2026 build.log; Calculations2026 enumerated submission import closure. No solution sorry axiom appears in L25. |
| L28 | Summary, §10.1: rerun does not referee the manuscript or check official-statement correspondence; cache, toolchain and Comparator tools trusted | Verification scope | Rerun2026 runner and documented Comparator trust assumptions; clause-by-clause source reading L04–L09 is unchanged. Mathematical construction remains claimed. |

## Our Lean proof of MathDB's statements

| ID | Article locator and assertion | Status | Source or argument; limit |
|---|---|---|---|
| M01 | §§11.1–11.2: `Submission.solution : Problem.Target` for C and for D, by field-by-field conversion from OpenAI's theorems | Lean | NSBreakdown2026 Submission.lean at the two revisions. Conversions hold by unfolding definitions; initial and force conditions go from OpenAI's copy to MathDB's, a competing solution the other way. |
| M02 | §11.3: 608 modules moved to Lean 4.33.1 and Mathlib v4.33.1, 116 changed; renamed core lemmas, seven side goals, names and line breaks for MathDB's scanner; statements and definitions unchanged | Source record | NSBreakdown2026 README, THIRD_PARTY.md and BACKPORT.patch; the definition file and the two endpoint files compared byte for byte with Lean2026. |
| M03 | §11.4: local builds against MathDB's files identified by hash; three standard axioms; two controls failed as required | Execution record; endpoints Lean | NSBreakdown2026 docs/verification.md. Comparator was not run on this repository by us. |
| M04 | Summary, §11.4: MathDB's verifier accepted C at 11:01 UTC and D at 11:22 UTC on 23 December 2026, with the stages, reason, toolchain, kernel replay, library audit and module cache listed | Dated source record | MathDBProofs2026; selected fields in evidence/mathdb/verification-records.json. The stage names and the quoted replay and audit fields are MathDB's; the records do not describe them further. Module cache: C reused 0, kept 595; D reused 588, kept 607. That D's reused modules came from the check of C is our inference. |
| M05 | §11.5: the check settles the formal statements; it is not a second proof of the mathematics, a review of the manuscript, a judgement of fidelity to Fefferman, or a statement about A or B | Logical scope | M01–M04, L04–L09, L16–L18; MathDBTargets2026 README on what a proof settles. |

## The unforced claim

| ID | Article locator and assertion | Status | Source or argument; limit |
|---|---|---|---|
| U01 | Summary, §12.1: smooth data without force that blow up in finite time, on R3 with compact support and bounded energy, and on T3 | claimed | AB2026 abstract and Theorem 1.1. Depends on U02, U03 and U04. |
| U02 | §§12.1, 12.4, (34): a profile gives such blow-up, with the stated rates and convergence | claimed | AB2026 Theorem 1.1 p. 3, §1.3, §§4–6, Lemmas 4.4, 5.1, 6.1–6.3. Architecture and statements read; estimates not audited. ABLean2026 contains a formal version without rates, not compiled by us. |
| U03 | §§12.1, 12.5: a certificate gives a profile; explicit conditions on finitely many functions and numbers give a certificate | claimed | AB2026 Theorem 7.1 p. 35 (a certificate includes estimates for every perturbation, p. 3) and Proposition B.14 pp. 49, 69–70; Propositions B.1 and B.4 are proved only in ABLean2026. |
| U04 | Summary, §§12.1, 12.6, 14, Figures 1 and 6: a certificate exists and has been verified by a rigorous computation | claimed; not public in the records cited | AB2026 p. 4. Neither the data nor the computation was public on 24 December 2026 in the records cited: not in AB2026 (p. 1, “will be released soon”), not in ABLean2026 (README) at `ad53419d`, still the repository head on that day (U17), and MathDB2026 (status of 24 December 2026, 08:46 UTC) calls them unavailable. A search cannot establish absence elsewhere (L22). |
| U05 | §12.2: the paper leaves the passage from a singular solution to nonexistence of every global competitor to its formal proof; uniqueness results are named in the notes | Source record | ABLean2026 lean/README.md, section “Theorem 1.1”, citing Tao2013. |
| U06 | Contribution, §12.2, (29): the package's formal conclusions imply MathDB's C and the negation of its A, and MathDB's D and the negation of its B (`space_gives_C`, `space_refutes_A`, `torus_gives_D`, `torus_refutes_B`) | Lean | UnforcedChecks2026 bridge-check.json, bridge.log, make_bridge.py: compiled on our own computer with Lean 4.34.1, Mathlib d13f23b7, as one file importing only Mathlib; three standard axioms; the control that also requires the authors' equation at t=0 fails. Checked against script-made copies of ABLean2026 Challenge.lean at ad53419d and of MathDBTargets2026's four statement files at a112aa39 (hash-checked), not in MathDB's environment (Lean 4.33.1, Mathlib 0df444a3) and not against the authors' compiled package. An implication; no breakdown is proved. |
| U07 | §12.3, (30)–(32): discretely self-similar ansatz, profile equation and bounds | Definition; proved change of variables; computed polynomial instance | AB2026 (1.2)–(1.4) p. 2; chain rule; UnforcedChecks2026. J and Q in the article are R and q in the preprint; J is a linear isometry, a rotation possibly composed with a reflection (AB2026 Theorem 1.1, p. 3). |
| U08 | §12.3: Leray's self-similar form, and no nonzero solution of that form under integrability conditions | proved, classical | NRS1996; Tsai1998; as stated in AB2026 pp. 1 and 5. Leray1934 proposed the form. |
| U09 | §12.3, (33): core exponents −1/2, 1/2, −1/4; comparison with (12) | computed; claimed scales | UnforcedChecks2026. The gradient norm is AB2026 p. 3 and Lemma 4.2. |
| U10 | §12.3: under (32) the energy in a fixed ball is bounded and the cube integral over the unit ball grows at most logarithmically; consistency with B10 | proved; computed integral | The first bound of (32) in the original variables; radial integration in UnforcedChecks2026. An upper bound for u*, not a proof of consistency for the full solution. |
| U11 | §12.3: Type I singularities excluded for axisymmetric flows; lower bound for the period when J is the identity | proved, as recalled in the source | AB2026 p. 5 with its references. Originals not read. |
| U12 | §12.3: symmetry, shape and period of the computed approximate profile; factors per period | claimed; computed factors | AB2026 p. 4, Appendix C pp. 70–72. exp(−0.18)≈0.84 and exp(−0.36)≈0.70 from the rounded period. |
| U13 | §12.5, (35): a small residual, a bounded inverse and a bounded quadratic term give an exact solution nearby | proved | Contraction argument given in the text. A model: the preprint also uses a fixed-point theorem for the parameters. |
| U14 | §12.5: added force terms and constraints, whose coefficients vanish at the end | claimed | AB2026 §§1.3, 7.1–7.4, Proposition 7.10. |
| U15 | §12.5: the conditions force the constant above 98.3 and the distance below 0.017; gradient norm of order 10^4 | claimed conditions; computed consequences | AB2026 pp. 4 and 70, (7.15), (7.21), (7.25), (7.27), (B.22); UnforcedChecks2026 recomputes the bounds from the printed constants. The norm 10^4 is the authors' numerical value. |
| U16 | §12.6: 2,257 modules and 601,314 lines in the closure of Solution.lean, no prohibited tokens, every breakdown theorem there conditional | computed lexical audit | UnforcedChecks2026 package-audit.json at revision ad53419d. Not a build and not an axiom check. |
| U17 | §12.6: package revision, versions, absence of certificate data, not rebuilt after the last patch | Source record | ABLean2026 README; repository head queried on 24 December 2026. |
| U18 | §13: comparison table | Source comparison | Rows from Manuscript2026, AB2026, Lean2026, ABLean2026, with statuses as in the rows above. |
| U19 | §13: the claims are compatible; the unforced one would give C and D, the forced one gives nothing about A or B | proved quantifier comparison | P17, L23. |

The figures are explanatory material, not additional numerical evidence. Figure 6
restates rows L01–L02, M01–M04 and U02–U06.
Their captions distinguish exact scale powers and toy algebra from schematic
geometry. No figure from another exposition is reused.
