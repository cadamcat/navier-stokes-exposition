---
title: "A smooth force and a singular fluid"
subtitle: "Two Navier–Stokes breakdown claims and what has been formally proved"
author: "Yao Xu"
date: "Version 1.3, 24 December 2026"
bibliography: refs.bib
fontsize: 11pt
geometry: margin=23mm
---

# Summary {-}

Picture water filling all of space. At every point and instant it has a velocity. In a smooth flow, that velocity changes smoothly across space and time. The three-dimensional Navier–Stokes equations describe its evolution under transport, pressure, viscosity and an external force. The regularity question asks whether smooth initial motion can lose this smoothness in a finite time.

Two claims made in 2026 say that it can. On 8 September, OpenAI announced a construction for flows driven by a force; it attributes the written proof and the Lean formalization to an internal AI system. A smooth external force sets a fluid in motion from rest. The speed becomes unbounded in finite time while the total kinetic energy stays bounded, for every positive viscosity, in the whole space and on the three-dimensional torus. The manuscript presents this as a proof of alternatives C and D of Charles Fefferman's official formulation of the Millennium problem, which admits a force that stays smooth and decaying for all time, including through the singular time [@Announcement2026; @Manuscript2026, Theorem 1.1 and Corollary 10.6]. On 20 November, Levent Alpöge and Tristan Buckmaster posted a preprint that claims blow-up with no force at all, from smooth initial velocities in both settings. That would disprove alternatives A and B, the two regularity statements, and give C and D again with zero force [@AB2026, abstract and pp. 1–3].

The evidence for the two claims differs in kind. OpenAI's Lean development proves its final statements of C and D without any unproved hypothesis about the construction. On 9 November 2026 we rebuilt it from source at the pinned revision; both axiom lists contain only the three standard foundational axioms, and two kernels accepted the solution [@Rerun2026]. On 23 December 2026 our own Lean proofs of MathDB's formal statements of C and D, which carry OpenAI's theorems over to those statements, passed MathDB's automatic verifier [@NSBreakdown2026; @MathDBProofs2026]. The unforced claim rests on a numerical certificate: a finite body of data that has to satisfy explicit inequalities. The preprint and its Lean package argue that such a certificate implies blow-up. On 24 December 2026 neither the certificate nor the computation that verifies it was public in the records cited here: neither is in the preprint or in the authors' repository, whose head that day was still the revision `ad53419d`, and MathDB's status of that day calls them unavailable [@AB2026, p. 4; @ABLean2026, README; @MathDB2026].

Three points set the scope. Neither claim has a completed independent referee report in the records cited here: Clay's page labels the problem Active, and MathDB lists both claims as unverified [@ClayStatus2026; @MathDB2026]. A Lean proof settles the formal statement it proves; that the formal statements of C and D say what Fefferman asks is a matter of reading definitions, which Section 9 does clause by clause. And nothing formally proved so far decides A or B. A breakdown with a force is compatible with a positive answer to either, and the unforced claim still lacks its numerical premise in public.

Each claim carries one of five labels:

- **proved**: established in accepted published work, or by a complete elementary argument given here;
- **claimed**: asserted in the cited source, with no completed independent referee report publicly known;
- **computed**: checked by the exact computations in the accompanying [evidence package, version 1.2.0](evidence/README.md);
- **Lean**: a named formal proposition that we compiled, with the revision and the kernel evidence stated;
- **heuristic**: an explanatory picture that proves nothing.

A formal theorem whose source we read but did not compile stays **claimed**. The claim ledger also identifies definitions, historical dates and observations about sources.

**Contribution.** The mathematical results belong to the authors cited. This article explains them for readers with multivariable calculus, compares the formal and official statements clause by clause, checks elementary calculations and reruns OpenAI's pinned Lean development. It presents our Lean proof of MathDB's statements of C and D from OpenAI's theorems (Section 11), and a second Lean proof, checked with Lean 4.34.1 against copies of both sets of definitions and not in MathDB's environment, that the unforced claim's formal conclusions would settle all four of MathDB's statements (Section 12.2). It gives a dated account of what is and is not available to check, including an October critique that documents two places where OpenAI's formal proof uses a different estimate from the manuscript. The analytic cores of both papers are explained, not reproved.

# The mechanism and a reading route {-}

**Claimed, with a force:** start by designing the flow, then define the force as what is left over in the equation: its residual. The force must stay smooth through the time when the velocity blows up. A collapsing vortex core supplies the concentration, and oscillatory pulses supply the missing momentum stress. Ordered corrections remove the residual's singular behavior at every derivative order. Comparison then excludes every global smooth solution with uniformly bounded energy on the whole space for the same data and force; rescaling and periodization give the corresponding exclusion in the smooth periodic class on the torus. The construction and comparison are **claimed**; the final compactness implication is **proved**, conditional on them, and the C/D endpoints are **Lean** [@Manuscript2026, §§2–3, 10; @Lean2026; @Rerun2026].

**Claimed, without a force:** there is no force to absorb a residual, so the flow must solve the equations exactly. The preprint looks for a flow that repeats itself on smaller and smaller scales as the singular time approaches. A computer finds a field that nearly does so. A certificate, if its inequalities hold, gives an exact repeating flow close to it, whose energy need not be finite. A stability argument then produces a finite-energy solution, with smooth and compactly supported initial velocity, that approaches the repeating flow and becomes singular with it [@AB2026, §1.3].

For the forced claim in about ten minutes, read Section 2 and Figure 1 for the statement, Section 5 for the residual, Section 6.2 and Figure 3 for stress, Section 7.2 and Figure 4 for every-order correction, and Sections 8.2–8.3 and Figure 5 for comparison and the torus. For the unforced claim, read Sections 12–13 and Figure 6. Sections 1, 3–4 and 6.1, including Figure 2, are optional background on the equations, earlier results, scales and coordinates. For the audit, read Sections 9–11 and 12.6 alongside the [claim ledger](CLAIMS.md), [source locators](SOURCES.md) and [execution evidence](evidence/README.md#lean-rerun). Section 14 gives the status on 24 December 2026. A notation key follows it.

# 1. What the equations say

Write \(x=(x_1,x_2,x_3)\) for position and \(t\geq0\) for time. The unknown velocity \(u(x,t)\) is a vector, and pressure \(p(x,t)\) is a scalar. With density normalized to one, the equations are
\[
\partial_tu+(u\cdot\nabla)u
=\nu\Delta u-\nabla p+f,
\qquad \nabla\cdot u=0,
\qquad u(x,0)=u_0(x).
\tag{1}
\]
Here \(\nu>0\) is viscosity and \(f\) is the externally applied force per unit mass [@Fefferman2006, pp. 1–2].

The first two terms describe acceleration. If a fluid particle follows a path \(X(t)\) with \(X'(t)=u(X(t),t)\), the chain rule gives
\[
\frac{d}{dt}u(X(t),t)
=\partial_tu+(u\cdot\nabla)u
\quad\hbox{at }(X(t),t).
\tag{2}
\]
The second term is nonlinear: velocity determines both the motion and the directional derivative along it. The Laplacian \(\Delta u\) tends to smooth differences in velocity. Pressure enforces compatibility with incompressibility. For smooth fields, taking the divergence of the momentum equation yields
\[
-\Delta p=\sum_{i,j=1}^3(\partial_i u_j)(\partial_j u_i)-\nabla\cdot f.
\tag{3}
\]
These are **proved** differential identities. Equation (3) shows why pressure cannot be adjusted freely at each point: recovering it requires solving a spatial equation with appropriate conditions at infinity or on a periodic cell.

Incompressibility says that the flux out of a tiny volume balances the flux in. A smooth flow therefore preserves the volume occupied by the same fluid particles. A region selected by a velocity threshold, or used to describe a singularity, need not contain the same particles at successive times. Its volume may shrink without violating incompressibility.

Here smoothness means \(C^\infty\): all space and time derivatives exist and are continuous, with a one-sided interpretation at \(t=0\). This is stronger than continuity and different from analyticity. A smooth function can have every derivative zero at a point and still be nonzero nearby. For instance,
\[
g(s)=
\begin{cases}e^{-1/s^2},&s\ne0,\\0,&s=0\end{cases}
\tag{4}
\]
is smooth and flat at zero. Differentiation gives a polynomial in \(1/s\) times \(e^{-1/s^2}\); the exponential tends to zero faster than every such polynomial grows. Every derivative therefore extends by zero. Its Taylor series at zero is identically zero, although \(g(s)>0\) for \(s\ne0\) (**proved**). This distinction matters for the force in the announced construction.

For the whole space the kinetic energy is
\[
E(t)=\frac12\int_{\mathbb R^3}|u(x,t)|^2\,dx.
\tag{5}
\]
This integral measures total motion. A very large velocity confined to a sufficiently small region can have small energy. Breakdown of smoothness need not mean infinite energy, a hole in the fluid, or failure of every weaker notion of solution.

# 2. Four alternatives, with different quantifiers

Fefferman's problem pairs two domains with two kinds of conclusion. The torus \(\mathbb T^3=\mathbb R^3/\mathbb Z^3\) is a unit cube with opposite faces identified: the fields are period one in each spatial direction. It has no solid wall. A periodic lift repeats throughout \(\mathbb R^3\) [@Fefferman2006, alternatives A–D].

| Alternative | Domain | Data and force | Requested conclusion |
|-----|---|------------|------------|
| A | \(\mathbb R^3\) | Every smooth, divergence-free, rapidly decaying \(u_0\); \(f=0\) | A global smooth solution with uniformly bounded energy |
| B | \(\mathbb T^3\) | Every smooth, divergence-free periodic \(u_0\); \(f=0\) | A global smooth periodic solution |
| C | \(\mathbb R^3\) | Some admissible smooth \(u_0,f\) | No global smooth solution with uniformly bounded energy |
| D | \(\mathbb T^3\) | Some admissible smooth periodic \(u_0,f\) | No global smooth periodic solution |

Each alternative is posed for every positive viscosity. A and B ask for global smooth existence for all admissible initial velocities, with no force. In C and D the solver chooses the initial velocity and force to exclude a global smooth solution with bounded energy on the whole space in C, or a global smooth periodic solution in D. The official formulation explicitly accepts a proof of any one alternative; C and D are part of the stated problem.

The two rows are linked in one direction. Zero is an admissible force in C and D. If A fails at some viscosity, then some admissible datum has no global smooth solution of bounded energy with zero force, which is what C asks for at that viscosity. The substitution \(u(x,t)\mapsto c\,u(x,ct)\), \(p(x,t)\mapsto c^2p(x,ct)\) multiplies the viscosity by \(c>0\) and carries the failure to every other viscosity. A disproof of A therefore proves C, and in the same way a disproof of B proves D (**proved**). A breakdown that uses a nonzero force says nothing about A or B.

“Admissible” has substantial content. In C, for every spatial multi-index \(\alpha\), time derivative order \(m\), and decay order \(K\), one requires constants such that
\[
|\partial_x^\alpha u_0(x)|\leq C_{\alpha K}(1+|x|)^{-K},
\qquad
|\partial_x^\alpha\partial_t^m f(x,t)|
\leq C_{\alpha mK}(1+|x|+t)^{-K}.
\tag{6}
\]
The constants are independent of \(x\) and \(t\geq0\). In D, initial data and force are periodic; the force condition becomes
\[
|\partial_x^\alpha\partial_t^m f(x,t)|
\leq C_{\alpha mK}(1+t)^{-K}.
\tag{7}
\]
Both force requirements cover the singular time and every later time. A formula that becomes infinite at the proposed blowup time is inadmissible even if it is smooth at every earlier time. Neither alternative requires the force to be small, analytic or divergence-free [@Fefferman2006, (4)–(5), (8)–(9)].

In C the excluded solution has smooth velocity and pressure and one finite energy bound for all nonnegative times. Its velocity derivatives and pressure need not decay rapidly. Imposing those extra conditions would exclude fewer competitors and weaken the nonexistence assertion. In D, the appended Clay errata require both pressure and velocity to be periodic. No finite energy over all of \(\mathbb R^3\) is required for a nonzero periodic lift. Smoothness gives finite energy on each compact cell at each fixed time [@Fefferman2006, (6)–(7), (10)–(11), errata p. 6].

An explicit singular branch alone does not establish nonexistence. Suppose one constructs \(u,p\) on \(0\leq t<1\) with \(\sup_x|u(x,t)|\) unbounded as \(t\uparrow1\). One must also exclude every global smooth pair with bounded energy on the whole space, or in the periodic class on the torus, with the same force and initial data. Comparison or uniqueness must connect any such pair to the branch that blows up. Section 8 returns to this step.

![**Figure 1 — The four alternatives.** Columns: whole space and unit torus; rows: global smooth existence and admissible breakdown. A and B range over every admissible initial velocity with zero force; C and D choose an initial velocity and a smooth force together. Each alternative is posed for every viscosity \(\nu>0\), and the official formulation accepts any one of them. The construction with a force addresses C and D (**claimed**, September 2026). The construction without a force would make A and B false, and so give C and D with zero force (**claimed**, November 2026).](figures/fig1-alternatives.svg){width=100%}

# 3. What was already known

## 3.1 Energy controls an average

For a smooth solution with compact spatial support, take the dot product of (1) with \(u\) and integrate. Incompressibility turns the transport and pressure terms into divergences:
\[
u\cdot(u\cdot\nabla)u
=\nabla\cdot\left(\frac{|u|^2}{2}u\right),
\qquad
u\cdot\nabla p=\nabla\cdot(pu).
\]
Integration by parts gives
\[
\frac{dE}{dt}+\nu\int|\nabla u|^2\,dx
=\int f\cdot u\,dx.
\tag{8}
\]
The same calculation holds on a periodic cell because opposite boundary contributions cancel. This identity is **proved** under the stated smoothness and support or periodicity assumptions. Without force, energy decreases; with force, the right side is the rate of work.

The estimate controls \(u\) in a spatial square-integral norm and the time integral of \(|\nabla u|^2\). It does not bound \(\sup|u|\) or every derivative. Converting these bounds into pointwise smoothness in three dimensions is a major difficulty. Section 4 explains why through scaling.

## 3.2 Global weak solutions

Leray's 1934 work and Hopf's later treatment established global finite-energy weak solution theory. A weak solution satisfies the equations after multiplication by smooth test fields and integration by parts. Derivatives then fall on the test fields, so the velocity need not have all the derivatives in (1). Leray–Hopf solutions also satisfy an energy inequality, the weak counterpart of (8) (**proved**, classical existence theory) [@Leray1934; @Hopf1950; @Fefferman2006, pp. 3–4].

For example, a typical transport integral in the weak formulation involves \(u_i u_j\partial_j\phi_i\). A square-integrable velocity makes the quadratic product locally integrable; it need not make \(\partial_j u_i\) continuous. Passing to a weak limit of smooth approximations can preserve the integral equations while losing pointwise derivative control.

Global weak existence leaves smooth existence unsettled. A smooth, compactly supported force is compatible with the usual forced weak theory, so the announced failure of smooth continuation does not mean all solutions disappear after the singular time. Nor does the announcement alone establish nonuniqueness of Leray–Hopf continuations for its particular data and force.

## 3.3 Local existence, small data and special large data

Classical theory gives a smooth solution for a short time from smooth admissible data. For arbitrary large data the guaranteed interval depends on the datum. For the unforced equation, sufficiently small divergence-free initial data in a critical norm give global solutions. For example, the Fujita–Kato theory uses small \(\dot H^{1/2}(\mathbb R^3)\) norm relative to viscosity \(\nu\) (**proved**) [@FujitaKato1964; @Miller2020, Theorem 1.8; @Fefferman2006, p. 2].

The strategy starts with heat diffusion and treats nonlinear transport as a perturbation. Smallness makes the perturbation controllable over all time. Without smallness, the same argument gives only a local interval. With an arbitrary external force, small initial velocity alone gives no such global conclusion.

Smallness need not mean small speed at every point. The norm and geometry matter. Evan Miller's paper associated with arXiv:1909.09125 proves regularity for quantitatively almost-two-dimensional initial data in the unforced equation, including certain data large in critical norms (**proved**). The closer the relevant three-dimensional components are to a two-dimensional configuration, the more total size the hypotheses permit [@Miller2020, Theorem 1.9]. The theorem does not cover all large three-dimensional data.

## 3.4 Partial regularity and continuation criteria

Caffarelli, Kohn and Nirenberg proved that the singular set of a suitable weak solution has zero one-dimensional parabolic Hausdorff measure. This includes the smooth forces satisfying (6) (**proved**) [@CKN1982; @Fefferman2006, p. 4]. “Suitable” includes a local energy inequality. “Parabolic” measures time with the weight of two spatial dimensions, reflecting heat diffusion: a spatial scale \(r\) accompanies a time scale \(r^2\). This greatly limits a possible singular set but still allows a single singular point, which has zero such measure.

Continuation criteria specify quantities that must become uncontrollable if smoothness fails. For the unforced Euler Cauchy problem on \(\mathbb R^3\), Beale, Kato and Majda work in the classical \(H^s\) continuation class, with integer \(s\geq3\): on each interval before breakdown the velocity belongs to \(C([0,T];H^s)\cap C^1([0,T];H^{s-1})\). Here \(H^s\) requires square-integrable spatial derivatives through order \(s\), beyond joint smoothness alone. A finite maximal existence time in this class forces
\[
\int_0^T\|\omega(t)\|_{L^\infty}\,dt=\infty,
\qquad \omega=\nabla\times u.
\tag{9}
\]
This is a **proved** Euler criterion, not an unqualified statement about every forced Navier–Stokes equation [@BKM1984; @ChenPavlovic2011, Theorem 1.1; @Fefferman2006, p. 3]. Vorticity measures local rotation. Its stretching by a three-dimensional velocity gradient is one source of possible growth.

For the unforced Navier–Stokes Cauchy problem on \(\mathbb R^3\times(0,T)\), Escauriaza, Seregin and Šverák proved that a finite-energy Leray–Hopf solution in strong \(L^\infty(0,T;L^3(\mathbb R^3))\) is regular. In particular, a classical solution in the usual Cauchy class cannot break down at a finite time while that norm stays bounded (**proved**) [@ESS2003, Theorem 1.3, p. 214]. Here
\[
\|u(t)\|_{L^3}=\left(\int|u(x,t)|^3\,dx\right)^{1/3},
\]
and \(L^\infty_t\) means an essentially uniform bound in time. The spatial \(L^3\) norm is strong, not weak spatial \(L^3\). These hypotheses matter: applying a continuation theorem to a different force class requires checking the corresponding version.

## 3.5 What nearby blowup results teach

Terence Tao constructed finite-time blowup for an averaged three-dimensional Navier–Stokes equation, published in 2016 (**proved**). Its modified quadratic operator retains the energy cancellation but differs from the original transport operator. Thus energy cancellation and broad analytic size bounds alone cannot guarantee regularity across this class of equations. An argument for the original equation must use more of its structure [@Tao2016, abstract and §1].

Guo Luo and Thomas Hou's computations exhibited a potential Euler singularity at the wall of a periodic cylinder. Jiajie Chen and Thomas Hou subsequently developed a computer-assisted proof for smooth finite-energy data in that boundary Euler setting (**proved**, published account and rigorous-numerics component). Their method establishes stability of an approximate rescaled profile through rigorous error bounds [@LuoHou2014; @ChenHou2025, Theorem 1; @ChenHouII2025]. Their Part I gives the detailed analysis [@ChenHouI2026, Theorem 2 and §6].

The domain and viscosity are decisive. Euler has \(\nu=0\), and the cylinder wall affects the mechanism. The theorem supplies no positive-viscosity Navier–Stokes counterexample on the whole space or boundaryless torus. The same announcement separately claims finite-time breakdown of unforced Euler flow on \(\mathbb R^3\) from smooth, compactly supported, divergence-free data, with a companion manuscript and the endpoints `Euler.euler_breakdown_R3` and `Euler.exists_compact_smooth_euler_singularity` in the pinned repository (**claimed**) [@Announcement2026; @Lean2026, README and review metadata]. Our full build compiled the Euler library and printed those endpoints' axiom lists; our separate axiom command, Comparator run and clause-by-clause problem comparison cover Navier–Stokes.

# 4. Scaling: how energy can miss concentration

On \(\mathbb R^3\), for \(\lambda>0\), the parabolic rescaling of a solution is
\[
u_\lambda(x,t)=\lambda u(\lambda x,\lambda^2t),\quad
p_\lambda(x,t)=\lambda^2p(\lambda x,\lambda^2t),\quad
f_\lambda(x,t)=\lambda^3f(\lambda x,\lambda^2t).
\tag{10}
\]
Every term of the momentum equation gains the same factor \(\lambda^3\); viscosity stays fixed. For this calculation, take all spatial norms and energies over \(\mathbb R^3\). A change of variables gives
\[
\|u_\lambda(t)\|_{L^p}
=\lambda^{1-3/p}\|u(\lambda^2t)\|_{L^p},
\qquad E_\lambda(t)=\lambda^{-1}E(\lambda^2t).
\tag{11}
\]
These are **proved** by the chain rule and substitution; their powers were also **computed** exactly [@Calculations2026]. Spatial dilation changes a torus's period, so (11) is not a formula for norms over a fixed periodic cell.

The \(L^3\) norm is scale invariant, or critical. Energy decreases as \(\lambda\) increases and compresses the flow to finer spatial scales. This makes the three-dimensional energy estimate supercritical: a small energy budget can conceal activity at ever smaller scales. Scaling permits this concentration without proving that the original equation produces it.

The announced vortex has two distinct length scales. Put \(\tau=1-t\). After choosing the other profile parameters, the manuscript fixes a sufficiently small \(h>0\). Its schedule includes
\[
T_d=e^{M_d}+10,\qquad
0<h<\min\{1/100,\lambda,e^{-T_d}\},
\]
with further smallness choices in the profile construction; \(\lambda\) here is a profile parameter. The coarse bound \(h<1/100\) alone does not make a numerical value admissible [@Manuscript2026, Lemma 4.8, p. 35, and Appendix A.2, (A.6), p. 129]. We keep \(h\) symbolic. On a fixed central similarity region, the leading scales are
\[
R\sim\tau^{1/2},\qquad
L\sim\tau^{1/2-h},\qquad
U\sim\tau^{-1/2-h}.
\tag{12}
\]
Here \(R\) is radial width, \(L\) is axial length, and \(U\) describes the axial and swirling speeds. Since \(R/L\sim\tau^h\to0\), the core becomes more slender while both lengths shrink [@Manuscript2026, §§2.1, 3.1].

Multiply the two radial dimensions and one axial dimension. Then multiply by speed squared, or by the squared radial gradient scale:
\[
\begin{aligned}
\text{core volume}&\sim R^2L\sim\tau^{3/2-h},\\
\text{core energy}&\sim U^2R^2L\sim\tau^{1/2-3h},\\
\int_{\mathrm{core}}|\nabla_r u|^2\,dx
&\sim (U/R)^2R^2L\sim\tau^{-1/2-3h}.
\end{aligned}
\tag{13}
\]
The exponents are **computed**; the manuscript states the same core scales and the threshold \(h<1/6\) (**claimed**) [@Manuscript2026, §2.1, p. 4; §3.5, p. 16]. The core energy tends to zero, and the last power is time integrable when \(h<1/6\), which includes the manuscript's much smaller range. Growing peak speed is therefore consistent with bounded energy and finite integrated dissipation. The full energy bound still requires control of the exterior and corrections.

The same scale calculation gives
\[
\|u\|_{L^3(\mathrm{core})}\sim\tau^{-4h/3},
\qquad
\int_{\mathrm{core}}|u|^5\,dx\sim\tau^{-1-6h}.
\tag{14}
\]
The \(L^3\) norm is the scale-invariant spatial norm of Section 3.4. The fifth power enters through the scale-invariant space-time integral \(\int_0^1\!\!\int|u|^5\,dx\,dt\) in the Ladyzhenskaya–Prodi–Serrin condition [@ESS2003, Theorem 1.2, pp. 213–214]. At these core scales its time integral diverges, since \(\int_0^{\tau_0}\tau^{-1-6h}\,d\tau=\infty\). Both critical quantities grow while the core's energy shrinks. These **computed** consistency checks do not apply an unforced continuation criterion to this forced solution.

The angular Reynolds number \(UR/\nu\) grows like \(\tau^{-h}\) at fixed viscosity. Radial diffusion still has rate \(\nu/R^2\sim\tau^{-1}\), while axial transport has rate \(U/L\sim\tau^{-1}\). Viscosity remains in the leading balance, so the construction needs a viscous profile [@Manuscript2026, §2.1, pp. 4–5].

![**Figure 2 — Speed and energy on different scales.** Left: core regions at three times, shown with particle trails, not material volumes, drawn with \(h=0.2\), outside the range \(h<1/6\) of (13), and with the anisotropy exaggerated (**heuristic**); the source requires a far smaller \(h\), fixed by its full parameter schedule. Right: the leading scale laws (12)–(13) and their logarithmic slopes, with all constants normalized to one; the exponents are **computed**, and the scales are the manuscript's (**claimed**). These are scale laws, not numerical data of the constructed solution.](figures/fig2-concentration.svg){width=100%}

# 5. The residual turns forcing into a design problem

For any smooth divergence-free trial velocity and pressure, define their momentum residual by
\[
\mathcal R(u,p)=\partial_tu+(u\cdot\nabla)u-\nu\Delta u+\nabla p.
\tag{15}
\]
Setting \(f=\mathcal R(u,p)\) makes the momentum equation hold. The difficulty is admissibility: if the chosen velocity blows up, its residual usually does too. The construction must arrange cancellations so that every derivative of \(\mathcal R\) extends smoothly through \(t=1\), while the velocity does not [@Manuscript2026, §2].

A simple trial field shows the obstruction. If \(u=\tau^{-a}V(x)\), then its time derivative has size \(\tau^{-a-1}\), its quadratic transport has size \(\tau^{-2a}\), and its viscous term has size \(\tau^{-a}\), before any spatial concentration is included. Choosing \(f\) to be their sum generally imports these singular powers into the force. Smoothness at every \(t<1\) is insufficient.

The manuscript proposes three layers (**claimed**, manuscript architecture). First, build a concentrating background vortex that balances the equation near its axis. Second, add disturbances in an annulus whose quadratic momentum transport repairs the background's leading error. Third, correct the remaining errors to every order, making the residual smooth while the leading velocity stays singular [@Manuscript2026, §§2–3].

The exact algebra behind the last step is useful. For a correction \(w\) and pressure correction \(\pi\),
\[
\begin{aligned}
\mathcal R(u+w,p+\pi)=\mathcal R(u,p)
&+\partial_tw-\nu\Delta w+\nabla\pi\\
&+(u\cdot\nabla)w+(w\cdot\nabla)u
+(w\cdot\nabla)w.
\end{aligned}
\tag{16}
\]
The identity follows by expanding the quadratic term (**proved**); polynomial instances were also **computed**. Each correction must be assessed in the full residual: removing one error can generate transport cross-terms, a new quadratic stress, and cutoff errors that the iteration must also control.

# 6. A collapsing vortex and an annular stress

## 6.1 Geometry with two shrinking lengths

Use cylindrical coordinates \((r,\theta,z)\). The manuscript's background is axisymmetric: its cylindrical components \(u_r,u_\theta,u_z\) do not depend on \(\theta\). In its central region, inward spiralling combines with axial outflow, carrying incoming fluid away along the axis as incompressibility requires. Other regions have radial outflow, and the axial profile is slightly asymmetric. A perfectly reflected drawing is only schematic [@Manuscript2026, §2.1 and Appendix B].

If a particle conserves angular momentum \(ru_\theta\), inward motion increases its angular speed. This spin-up picture is **heuristic**: the actual viscous profile also involves angular momentum transport, pressure and axial flow.

The manuscript introduces variables
\[
A=\frac12+h,\quad D=\frac12-h,\qquad
\tau=q(1-\eta^2),\quad z=q^D\eta,\quad X=\frac{r^2}{2q}.
\tag{17}
\]
On \(|\eta|\leq\eta_0<1\), \(q\) is comparable to \(\tau\), giving (12). The coordinates also distinguish approach to the singular point from approach to other points of the final-time slice [@Manuscript2026, §3.1].

At fixed \(\tau\), differentiation gives
\[
\frac{dz}{d\eta}
=q^D\frac{1-2h\eta^2}{1-\eta^2}>0
\quad (|\eta|<1).
\tag{18}
\]
Equivalently, \(q\) solves \(\tau=q-z^2q^{2h}\). On this coordinate surface, the derivative of the right side with respect to \(q\) is \(1-2h\eta^2>0\). Both identities were **computed** and follow directly from (17). Since \(z\to\pm\infty\) as \(\eta\to\pm1\) at fixed \(\tau>0\), they show that every \((z,\tau)\) with \(\tau>0\) determines \(q\) and \(\eta\) uniquely; profile existence requires a separate argument.

Profile existence is a substantial analytic task. Smoothness on the axis constrains cylindrical components. The inner profiles must join a viscous heat exterior, satisfy five radial moment conditions, and leave an error with a special sign geometry. The manuscript's Theorem 4.6 and Appendices A–C address these requirements together (**claimed**).

## 6.2 The error has to be realizable

Joining the balanced core to an exterior leaves a leading tangential residual in an annulus. The construction represents it by radial derivatives of stress components:
\[
R_\theta=-\left(\partial_r+\frac2r\right)T_{r\theta},
\qquad
R_z=-\left(\partial_r+\frac1r\right)T_{rz}.
\tag{19}
\]
The extra \(1/r\) factors express cylindrical geometry. Here \(T_{r\theta}\) and \(T_{rz}\) are the radial fluxes of azimuthal and axial momentum. Integrating (19) from the axis gives
\[
T_{r\theta}(r)=-\frac1{r^2}\int_0^r s^2R_\theta(s)\,ds,\qquad
T_{rz}(r)=-\frac1r\int_0^r sR_z(s)\,ds.
\]
A stress that starts at zero therefore returns to zero beyond the annulus exactly when \(\int_0^\infty r^2R_\theta\,dr=0\) and \(\int_0^\infty rR_z\,dr=0\). These two moment conditions permit compact localization [@Manuscript2026, §3.2 and Theorem 4.6].

Why should an oscillation supply stress? If a rapidly oscillating vector has the toy form \(w=a b\cos\phi\), where \(b\) is fixed, its phase average is zero but
\[
\langle w\otimes w\rangle=\frac{a^2}{2}\,b\otimes b.
\tag{20}
\]
Nonlinear transport involves quadratic products, so zero average velocity need not mean zero average momentum flux. Equation (20) follows by averaging \(\cos\phi\) and \(\cos^2\phi\) (**proved**). This explains the mechanism; the proof uses a different pulse formula.

There is a constraint. The coefficient \(a^2/2\) is nonnegative. In a two-dimensional toy model, directions \(b_+=(1,1)\) and \(b_-=(1,-1)\) generate matrices
\[
c_+b_+\otimes b_++c_-b_-\otimes b_-
=\begin{pmatrix}s&d\\d&s\end{pmatrix},
\qquad s=c_++c_-,\quad d=c_+-c_-,
\tag{21}
\]
with \(c_\pm\geq0\), hence \(|d|\leq s\). This **proved** constraint shows why waves cannot supply an arbitrary prescribed stress. In the actual construction, two realizable covariance directions generate an admissible cone for the relevant stress components. The background's target must lie inside that cone; Appendix C adjusts the shear while repairing the moment conditions (**claimed**).

![**Figure 3 — What oscillations can supply.** Left: a core, the annulus that carries the leading momentum deficit, and zero-mean oscillations whose quadratic products average to a nonzero flux (mechanism **claimed**; averaging identity (20) **proved**). Right: the toy cone of (21), with the permitted matrix \((s,d)=(2,1)\) and the impossible \((1,2)\) (**proved**). The actual admissible stress cone has its own profile-dependent directions; the link between the two is **heuristic**.](figures/fig3-annulus-cone.svg){width=100%}

# 7. Pulses, correction cycles and all derivative orders

## 7.1 Growth and decay are both used

The manuscript's disturbances are localized oscillatory pulses. Background shear changes their wavevectors and polarizations and amplifies the needed components; viscosity then damps them. This sequence delivers momentum flux in the annulus while controlling unwanted terms (**claimed**) [@Manuscript2026, §§6–7]. The pulses' dynamics, support and averaged stress must all fit the same viscous equation.

Localization also has to preserve incompressibility. Multiplying a divergence-free field by a cutoff \(c\) gives
\[
\nabla\cdot(cu)=\nabla c\cdot u,
\]
which generally is not zero. Instead one can localize a vector potential and take its curl:
\[
w=\nabla\times(cB),\qquad
\nabla\cdot w=0,
\qquad
\nabla\times(cB)=c\nabla\times B+\nabla c\times B.
\tag{22}
\]
These are **proved** differential identities; polynomial instances were **computed**. The extra term belongs to the correction; momentum cutoff errors still need control.

The manuscript uses an auxiliary two-torus to separate overlapping pulse labels and organize oscillations and their means. Averaging over these variables differs from evaluating the final fields along the physical phase map. The proof must control that discrepancy: the final claim concerns (1), with its physical nonlinear transport intact [@Manuscript2026, §§6–7].

## 7.2 Why a finite correction is insufficient

The radial scale makes axial diffusion lower order by a factor \(q^{2h}\), supplying a hierarchy for background corrections. Differentiation in space or time costs powers of the shrinking scales, however, so a residual small in value can still have large derivatives [@Manuscript2026, §5].

For an elementary comparison, \(s^M\sin(1/s)\) can tend to zero as \(s\downarrow0\), while sufficiently high derivatives fail to do so. Any fixed algebraic order of smallness leaves high enough derivatives unprotected. The required force is \(C^\infty\), so the construction needs estimates at every derivative order.

The manuscript organizes residual improvement into four ordered corrections: supported nonzero angular modes, averaged tangential stress, the residual with zero auxiliary mean, and a five-equation moment correction. The last preserves two existing integral constraints and cancels the linear contributions to three current defects, \((P,J_\theta,J_z)\). Its nonlinear remainders enter the next residual.

After every correction, the authors reconstruct pressure from the updated radial equation and include its axial contribution in the full residual (16). The order matters: one correction can disturb conditions established by another (**claimed**) [@Manuscript2026, §3.4, pp. 13–14; §8.6, p. 96; Proposition 9.6, pp. 107–108].

Proposition 9.6 raises the residual order, measured in powers of \(\varepsilon=q^h\), through
\[
\sigma_j=\frac15+\frac{j}{10}.
\tag{23}
\]
In physical variables, derivatives of order \(m\) of the stage-\(j\) residual are bounded by \(q^{h\sigma_j-K_m}\), up to logarithmic factors and a separately retained flat term. The loss \(K_m\) depends on \(m\) but not on the stage [@Manuscript2026, (9.18), p. 113]. Since \(h\sigma_j\to\infty\), the exponent eventually exceeds any prescribed \(N\). This allows the iteration to target smooth forcing at every order (**claimed**).

The sequence must define an actual smooth field. Shrinking cutoffs applied to potentials and pressure produce a locally finite realization for \(q>0\): on any region bounded away from \(q=0\), every sufficiently late correction vanishes, so only finitely many terms remain. The bounds control approach to \(q=0\). Proposition 9.9 asserts a final residual with every space-time derivative \(O(q^N)\) for every \(N\), on the bounded similarity sectors specified there (**claimed**) [@Manuscript2026, pp. 107, 114].

Much of the proof lies in these uniform pulse estimates, inversion with derivative losses, moment repair, positivity of amplitudes, and nonlinear remainder bounds. Section 4's scale calculation cannot supply them; this account explains their logical role.

![**Figure 4 — A correction cycle.** Four ordered corrections, with pressure reconstructed from the updated radial equation and the full residual updated after each; the five-equation moment solve preserves two constraints and corrects three defects. A complete pass raises the residual order \(\sigma_j\), and a separate smooth cutoff realization follows (**claimed**, manuscript architecture). The inset is the elementary identity (22) (**proved**). A finite number of passes does not yet give a smooth force through blowup.](figures/fig4-cycle.svg){width=100%}

# 8. From a local singularity to the official conclusion

## 8.1 Extending the force

To turn the local construction into an admissible force, the manuscript cuts off the potentials, azimuthal component and pressure away from the singular region. It arranges the force's derivative limits at the final time, then extends it past that time using compatible Taylor jets and shrinking cutoffs. Lemmas 10.2–10.3 assert a force in
\[
C_c^\infty(\mathbb R^3\times(0,\infty);\mathbb R^3).
\tag{24}
\]
This means smooth with compact support strictly inside positive time and in a compact spatial region. The force need not vanish near the singular point: the extension combines flat residual estimates in one similarity region with off-origin limits (**claimed**) [@Manuscript2026, §§10.1–10.2].

Compact support is stronger than Clay's decay requirement. Each derivative is bounded on the compact support and zero outside. Multiplication by any fixed power of \(1+|x|+t\) preserves boundedness, proving (6) for a force satisfying (24). Zero initial velocity satisfies every initial decay and incompressibility condition (**proved** consequences of the claimed witness properties).

The distinction between smooth and analytic matters here. Constantin, Ignatova and Vicol consider suitable weak solutions smooth on compact subsets before the candidate singular time. Their theorem assumes the specified anisotropic Type II bounds on the angular mean and its radial/axial derivatives through total order two, exact axisymmetry on a nonempty core at each time, and a force uniformly bounded in spatial \(C^2\) up to that time.

Under these assumptions, if the force is real analytic in the space variables, locally uniformly on compact pre-singular cylinders, then the candidate singular point is regular (**claimed**, preprint theorem). The uniform \(C^2\) bound is independent: the analyticity radius may deteriorate towards that time. They also rule out force identically zero near the point within this class. These restrictions on the mechanism neither give regularity for every analytically forced flow nor contradict Clay's smooth-force allowance [@CIV2026, Theorem 1.1, (1.5)–(1.8), and Remark 1.2(a)–(b), pp. 3–4]. Nor do they reach the unforced claim of Section 12, whose computed profile is not axisymmetric. Flatness at a point, as in (4), differs from vanishing on a neighborhood.

## 8.2 Energy and comparison

The completed construction asserts compact spatial support for velocity and pressure before time one, uniformly bounded energy, and unbounded speed along points approaching the origin. Lemma 10.4 obtains the energy and integrated dissipation bounds using the equation and the smooth compact force (**claimed**) [@Manuscript2026, §10.3]. The energy conclusion concerns the whole field, including all corrections.

Suppose a global smooth competitor \(v,P\) with uniformly bounded energy on the whole space existed with this force and zero initial data. Comparison must show \(v=u\) before time one. Subtracting the equations suggests an energy estimate for the difference. But the whole-space competitor need not have decaying derivatives or pressure: the argument must account for far-field fluxes without assuming more than Clay requires.

The manuscript's Lemma 10.5 addresses these fluxes through pressure recovery, cutoff flux bounds and expanding-ball energy estimates (**claimed**) [@Manuscript2026, §10.3, Lemma 10.5, pp. 121–123]. It is the manuscript's own comparison argument, not an appeal to a general uniqueness theorem. One intermediate estimate differs in Lean, as discussed in Section 10.

Once comparison is available, the final contradiction is elementary. The constructed supports lie in a fixed compact set \(K\). A global smooth \(v\) is bounded on the compact space-time set \(K\times[0,1]\). Equality with \(u\) for \(t<1\) contradicts the unbounded peak speed there. This is the **proved** final implication, conditional on the construction and comparison. It excludes every global smooth competitor with bounded energy on the whole space for the same data and force.

The construction is carried out at viscosity one. For \(\nu>0\), the fields
\[
u_\nu(x,t)=\sqrt\nu\,u(x/\sqrt\nu,t),\qquad
p_\nu(x,t)=\nu\,p(x/\sqrt\nu,t),\qquad
f_\nu(x,t)=\sqrt\nu\,f(x/\sqrt\nu,t)
\]
solve (1) with viscosity \(\nu\) and the same singular time (**proved** by the chain rule). A smooth competitor with bounded energy on the whole space at viscosity \(\nu\) rescales to one at viscosity one. This yields the conclusion for every positive viscosity and explains why the force in (25) may depend on \(\nu\) [@Manuscript2026, (10.22)–(10.23), p. 124].

## 8.3 Transferring the construction to the torus

The whole-space fields have compact support before blowup. Parabolic rescaling and a time shift place them strictly inside a unit spatial cell. Periodize by summing integer translates. At each point the separated supports ensure that different copies do not interact in the nonlinear term. Smooth periodic pressure is included. A periodic energy comparison then excludes a global smooth periodic competitor (**claimed**, Corollary 10.6) [@Manuscript2026, §10.5, pp. 125–126].

The periodic lift has no compact support in the whole space. Its force retains compact support in time, and all spatial derivatives are bounded on a cell, giving (7). No finite whole-space energy or decay at spatial infinity is asserted for a nonzero periodic lift. These are the domain changes required for D.

![**Figure 5 — Local construction, global conclusion.** Schematic norm envelopes: the force is smooth through time one, the speed grows towards it, the energy stays bounded. Comparison with any global smooth competitor with bounded energy on the whole space (manuscript Lemma 10.5, **claimed**) and the compactness contradiction (**proved**, given the construction) give C; rescaling and periodization give D (**claimed**, Corollary 10.6). A and B stay outside these arrows.](figures/fig5-tracks.svg){width=100%}

# 9. Reading the formal theorem against the official problem

## 9.1 Identify an endpoint before trusting a label

The inspected development is `openai/NavierStokesAndEuler` [@Lean2026]. The pinned revision is:

`f9e8bc5b38b6e212696e8a30e3e91517af887bbd`.

Its bridge endpoints are

- `NavierStokes.ComparatorBridge.navier_stokes_breakdown_R3`;
- `NavierStokes.ComparatorBridge.navier_stokes_breakdown_periodic`.

The submission exposes the same propositions in the namespace `NavierStokes.Comparator`. In mathematical notation the whole-space endpoint says
\[
\forall\nu>0\;\exists u_0,f:\quad
\operatorname{InitialDecay}(u_0)\ \land\
\operatorname{ForceDecay}(f)\ \land\
\neg\exists v,p\;\operatorname{GlobalSolution}_{\nu,u_0,f}(v,p).
\tag{25}
\]
Here the global solution predicate requires uniformly bounded energy on the whole space; the periodic endpoint replaces the three predicates with their periodic versions, including periodic velocity and pressure. The existential force may depend on viscosity. The final proofs obtain their candidates from the construction; they require no supplied vortex, residual estimate or blowup assumption. This is **Lean** evidence from the source and our rerun, discussed below; (25) is an explanatory transcription.

## 9.2 The clauses inside the predicates

The following comparison uses the pinned `ComparatorDefinitions.lean`; field names locate the formal requirements.

| Official requirement | Formal expression or field | Meaning and qualification |
|---|---|---|
| Three dimensions | `EuclideanSpace ℝ (Fin 3)` | Ordinary Euclidean three-space |
| Positive viscosity | `(ν : ℝ) (hν : ν > 0)` | Every positive real viscosity |
| Smooth initial data | `.smooth` for initial data | `ContDiff ℝ ∞` |
| Initial incompressibility | `.div_free` | Trace of the spatial derivative is zero |
| Initial decay (4) | `.decay` for initial data | Every derivative tensor and every decay order |
| Smooth force | `.smooth` for force | Joint `ContDiffOn` on \(\mathbb R^3\times[0,\infty)\) |
| Force decay (5) | `.decay` for force | Joint derivative tensors bounded by \(C/(1+\|x\|+t)^K\) |
| Momentum equation (1) | `.navier_stokes` | Within-time derivative, spatial derivative applied to velocity, vector Laplacian, pressure gradient and force |
| Incompressibility (2) | `.div_free` in the solution structure | Every position and nonnegative time |
| Initial condition (3) | `.initial_condition` | Exactly the same chosen \(u_0\) |
| Smooth velocity and pressure (6)/(11) | `.velocity_smooth`, `.pressure_smooth` | Joint smoothness within the closed future domain |
| Actual finite energy (7) | `.integrable` | `MemLp` of the norm with exponent 2, at every \(t\geq0\) |
| Uniform energy bound (7) | `.globally_bounded_energy` | One \(E\) with \(\int\|v(x,t)\|^2dx<E\) for all \(t\geq0\) |
| Periodic data and force (8) | `IsOnePeriodic` and periodic structure fields | Translation by each coordinate unit vector |
| Periodic force decay (9) | `.decay` for periodic force | Uniform spatial bound with denominator \((1+t)^K\) |
| Periodic velocity (10) | `.isOnePeriodic_velocity` | Period one in each direction at each nonnegative time |
| Periodic pressure, erratum | `.isOnePeriodic_pressure` | Explicitly included; no zero-mean normalization |
| No global admissible pair | `¬ (∃ v p, …)` | Nonexistence for the same force and datum |

To compare these requirements, first consider derivatives. A bound on a full derivative tensor's norm controls each coordinate mixed partial by evaluation on coordinate unit vectors. Conversely, at a fixed order there are finitely many coordinate entries, so bounds on them control the tensor norm with a changed constant. The tensor and componentwise decay formulations therefore express the same estimates.

Second, the formal decay order \(K\) ranges over real numbers, but integer orders suffice. For any real \(K\), choose a nonnegative integer \(N\geq K\). Since the denominator base is at least one, a bound with exponent \(N\) implies one with exponent \(K\). This **proved** comparison adds no decay demand on the witness.

Third, the energy predicate explicitly requires square integrability. A real-valued integral in Lean has a default value when the function is not integrable, so an integral inequality alone could misdescribe finite physical energy. Here `MemLp` closes that gap. Smoothness and physical finite Lebesgue energy imply the formal field. The formal inequality \(\int\|v\|^2<E\) matches Fefferman's (7); the factor \(1/2\) in (5) only changes the constant.

Finally, the formal time domain is closed, so the PDE uses within derivatives at time zero. An ambient smooth competitor restricts to the required within-domain smoothness; excluding the formal class therefore excludes the usual smooth competitors. The converse, when closed-half-space smoothness is defined by extension, invokes an extension result not reproved here. The constructed force is ambient smooth with positive-time compact support, so the witness presents no such difficulty.

On this reading, the source comparison finds no missing official clause. It does not supply a machine-checked equivalence between independently defined statements. In particular, the stronger construction properties in Theorem 1.1 are not imposed on the competing solutions in (25).

## 9.3 MathDB's four formal statements

MathDB's record of this problem lists four formal statements, for C, D, A and B. They are propositions to be proved, not proofs. Their eleven definition and structure bodies match the comparator definitions after removing comments and whitespace. The C and D statements have the same quantifiers and predicates as (25); the A and B statements set the force to zero and ask for existence [@MathDBTargets2026; @FormalConjectures2026]. There is no formal statement for the failure of A or B. The problem's folder in MathDB's repository holds two further tasks: copies of A and B with the same definitions and the same statement, and two added auxiliary lemmas [@MathDBTargets2026, problems/315852/problem.toml]. This article counts the four listed statements; the implication (29) of Section 12.2 was checked against those four only.

MathDB's repository marks every statement as not reviewed by a person, and says that a proof settles the Lean statement, while “whether that settles the problem is a separate question” [@MathDBTargets2026, README]. For C and D, Sections 9.1–9.2 are our answer to that question.

Matching text does not yet make a proof of one statement a proof of the other. MathDB fixes Lean 4.33.1 and its own Mathlib revision, while OpenAI's development uses Lean 4.34.0-rc2 and a different one. Section 11 describes the proof that closes this gap.

# 10. What was checked, and what remains under review

## 10.1 Execution evidence has a version

This section concerns the forced claim. The public records below were inspected as of 7 November 2026 unless a later date is given; our rerun took place on 9 November 2026. A successful run is evidence about the source revision and environment it actually used.

| Evidence | What it supports | Limit |
|---|---|---|
| This article's exact calculations | The powers, coordinate identities and specified algebraic checks in Sections 4–7 | No profile existence, all-order estimates or PDE solution proof |
| This article's source audit | Both final statement shapes, definition correspondence and absence of prohibited code tokens in the enumerated project import closures | Lexical source inspection; external library bodies were outside the scan |
| Our Lean rerun | The pinned development builds; both endpoint axiom lists contain only the three standard axioms; Comparator compares challenge and solution statements and both kernels accept | Execution evidence with the cache, toolchain and Comparator trust boundary described below |
| Upstream formalization metadata | The authors list the two endpoints and three standard axioms | The record calls its assessment self-assessed |
| Earlier independent checks | Public build/audit reports exist for the earlier `8937a8f…` revision | They do not establish execution of the later source tree |
| Our Lean proofs of MathDB's C and D | On 23 December 2026 MathDB's verifier accepted both, at the revisions of Section 11 | The same mathematics as OpenAI's development, on another toolchain and for MathDB's statements |
| Institutional status pages | On 24 December 2026 Clay says Active and MathDB says “CLAIMED SOLVED - unverified” | Neither label is a kernel transcript or a mathematical referee report |

Our rerun used a rented cloud Linux VM with 8 vCPUs and 50 GB RAM and the pinned Lean 4.34.0-rc2 toolchain. `lake build` exited 0 after 11,424 jobs and 103 minutes 23.528 seconds wall time. Our axiom check imported `NavierStokes.ComparatorSolution`; Comparator ran with `ComparatorChallenges/NavierStokes.json`. Both commands exited 0, and Comparator reported acceptance by nanoda and Lean's default kernel [@Rerun2026].

Separately, the source audit followed imports from each endpoint and searched code, excluding comments and strings. The submission closure contains 609 project modules and 382,514 lines, with no `sorry`, `admit`, new `axiom`, `native_decide`, `implemented_by`, `extern` or `unsafe` tokens. The four `sorry` warnings in the full build are intentional challenge placeholders, two in `ComparatorChallenges/NavierStokes.lean` and two in `ComparatorChallenges/Euler.lean`, all outside that closure. This is a lexical check, with the limits listed above [@Calculations2026; @Lean2026].

Our own `#print axioms` output for each submission endpoint gives
\[
\texttt{[propext, Classical.choice, Quot.sound]}.
\tag{26}
\]
These are the permitted foundational axioms, not assumptions of the Navier–Stokes construction. The authors' self-assessed `formalization.yaml` record reports the same lists; our logs supply the execution receipts [@Lean2026, review metadata; @Rerun2026].

Whether these statements express the official problem is the subject of Section 9's clause-by-clause reading. The evidence package records the tool versions and the exact commands [@Rerun2026].

Formal checking tests whether a proof term establishes a proposition from the allowed foundations. Reading definitions tests whether that proposition expresses the intended mathematics. Reproducible builds, compiler and library provenance, and independent kernels address further trust questions. Human review asks whether the manuscript's written steps are valid and communicate the actual proof. Each of these four tasks needs its own evidence.

## 10.2 Two concrete manuscript–Lean differences

On 6 October, Alexander Bastounis, Fabian Circelli and Anders C. Hansen posted a critique of faithful translation, including two comparisons with this development. This article checked both differences below against the original passages and the pinned source [@BCH2026, Examples 3.1 and 3.3].

The manuscript's Lemma 8.6 gives a torus inverse estimate with \(m+4\) input derivatives for \(m\) output derivatives. The named Lean bound `norm_derivativeWord_inverse_le` uses derivative bounds at `w.length + 5`. Requiring an extra derivative is a weaker regularity estimate. It may still be sufficient in a smooth, every-order construction, but it does not verify the sharper estimate as printed [@Manuscript2026, (8.19), p. 95; @Lean2026, inverse-bound locator].

The second difference concerns the pressure flux used in whole-space uniqueness. With \(w=v-u\), a smooth cutoff \(\phi_R(x)=\phi(x/R)\), \(\chi_R=\phi_R^8\), and
\[
A_R=\left(\int\chi_R|\nabla w|^2\right)^{1/2},
\qquad B_R=\|\phi_R^4w\|_{L^6},
\]
the manuscript bounds the absolute pressure flux by
\[
\frac{C_T}{R}\left[(B_R+1)B_R^{1/2}
+R^{-3/4}B_R^{3/4}\right].
\tag{27}
\]
The corresponding formal bound has the form
\[
C_P\left[(B_R^{1/2}+1)
\left(\frac{A_R}{R}+\frac1{R^2}\right)
+R^{-7/4}B_R^{3/4}\right].
\tag{28}
\]
The source contains the extra localized gradient norm and different exponents, and the formal uniqueness proof invokes this estimate. Equation (28) is not a literal translation of (27) [@Manuscript2026, (10.19), p. 123; @Lean2026, pressure-flux and uniqueness locators].

These differences show that the formal development does not check every intermediate manuscript estimate as printed. They neither give a counterexample to C or D nor exhibit a forbidden endpoint axiom. A formal proof can use a different sufficient estimate without certifying a stronger printed lemma. This article does not adjudicate the critique's broader computability claims or independently reprove either pressure estimate.

## 10.3 Mathematical engagement and manuscript versions

Constantin, Ignatova and Vicol's September preprint gives the structural analytic-force restriction explained in Section 8. Zhen Lei and Xiao Ren's September account develops the profile construction and an explanatory core model, leaving pulse cancellation outside Part I. Their Part II, posted on **4 November**, explains residual correction through oscillatory pulses; it falls outside the pre-November reception record. These works provide substantive mathematical engagement but no completed independent referee verdict on the whole manuscript [@CIV2026; @LeiRenI2026; @LeiRenII2026].

The mutable manuscript URL has yielded two recovered editions, of 165 and 166 pages. The later edition expands the historical attribution. It credits Córdoba and Martínez-Zoroa (forced three-dimensional Euler and porous-medium singularities) and Córdoba, Martínez-Zoroa and Zheng (forced hypodissipative Navier–Stokes) with amplification across scales under a controlled force. Its introduction also cites Albritton, Brué and Colombo for nonuniqueness of forced Leray–Hopf solutions [@Manuscript2026, §1.1, pp. 2–3]. This article cites the 166-page edition throughout. The recovered archive does not establish that every intermediate version was captured. The fixed Lean revision is a separate version identifier [@Manuscript2026; @Calculations2026]. On 24 December 2026 the publisher's file was still the 166-page edition, and the pinned Lean revision was still the latest in the public repository.

# 11. Our Lean proof of MathDB's statements of C and D

## 11.1 The statement

MathDB's statement of C reads in Lean:

```lean
∀ (nu : ℝ) (hnu : nu > 0),
  ∃ (u₀ : ℝ³ → ℝ³) (f : ℝ³ → ℝ → ℝ³),
    InitialVelocityConditionDecay u₀ ∧ ForceConditionDecay f ∧
    ¬ (∃ v p, NavierStokesExistenceAndSmoothnessRn nu u₀ f v p)
```

This is (25). For every positive viscosity there are an initial velocity and a force that satisfy (6), for which no smooth velocity and pressure with bounded energy solve the equations at all nonnegative times. The statement of D replaces the three predicates with their periodic versions. The clauses are those of the table in Section 9.2 [@MathDBTargets2026].

## 11.2 The bridge

MathDB's definitions and OpenAI's are two copies of one text, taken from the Formal Conjectures library. Lean still treats them as different: `Problem.ForceConditionDecay` and `NavierStokes.Comparator.ForceConditionDecay` are two constants, and a proof about one is not a proof about the other. The bridge converts between them, field by field, in the direction in which each is needed.

Fix a viscosity. OpenAI's theorem supplies \(u_0\) and \(f\) with the required smoothness and decay in OpenAI's copy, and these conditions are converted to MathDB's copy. Now suppose that MathDB's class contains a solution with these data. Converted the other way, it is a solution in OpenAI's class, and OpenAI's theorem says that there is none. Lean accepts every converted field because the two copies unfold to the same expression, so the bridge neither adds nor weakens an analytic condition. The result is a theorem `Submission.solution : Problem.Target` for C, and one for D (**Lean**) [@NSBreakdown2026, Submission.lean].

## 11.3 The port

MathDB checks proofs with Lean 4.33.1 and Mathlib v4.33.1, both older than the versions OpenAI used. The two final theorems depend on 608 modules of OpenAI's development. We moved these to the older versions, changing 116 of them. Almost all changes undo the renaming of core lemmas in Lean 4.34. Seven supply a side goal \(n\leq\infty\) that the older simplifier leaves open. The rest are names and line breaks: MathDB's source scanner rejected our first version because a line began with the identifier `constant`, which it reads as a declaration of an unproved constant. The definitions and the files that state the two final theorems are unchanged, and the repository lists every change in one patch [@NSBreakdown2026, README, BACKPORT.patch and docs/verification.md].

## 11.4 What was checked

Before submitting, we built both proofs against MathDB's own statement files, whose SHA-256 digests begin `98653b0c7ef5ef47` for C and `539ada7d7b4cb22d` for D [@MathDBTargets2026]. Each depends only on the three axioms of (26). Two controls failed as they should: MathDB's unproved template reports `sorryAx`, and a changed decay weight in MathDB's force condition breaks exactly the lemma that converts that condition [@NSBreakdown2026, docs/verification.md].

MathDB then ran its automatic verifier. Its public records show:

| | C, whole space | D, torus |
|--------|---------|--------|
| Registered statement, first 16 digits of its SHA-256 | `9f46f3270a232d37` | `0e6def75b848c442` |
| Proof repository, revision | `09775a12…` (v1.0.1) | `5348e575…` (branch `periodic`) |
| Verification completed, 23 December 2026 | 11:01 UTC | 11:22 UTC |
| Stages passed | interface, kernel, replay, dependencies, axioms | the same |
| Reason recorded | “kernel checked the frozen target; axiom audit passed” | the same |

The registered statements are the texts compared in Section 9.3; the statement files contain the same declarations in MathDB's module form. The records name the toolchain given above, a kernel replay described as “MathdbReplay: all runtime modules”, and a library audit by the method “leanchecker --fresh” on the module `MathdbLibraryAudit` [@MathDBProofs2026]. Their module cache reads 0 reused and 595 kept for C, and 588 reused and 607 kept for D. That the 588 reused modules came from the check of C is our inference; the records do not say where they came from.

## 11.5 What this establishes, and what it does not

MathDB's formal statements of C and D are theorems of Lean, from the three standard axioms (**Lean**). We checked OpenAI's theorems on its own toolchain in the rerun of Section 10.1. The transfer to MathDB's statements was checked on MathDB's toolchain, by us and by MathDB.

It is not a second proof of the mathematics. All of the analysis is OpenAI's formal development; ours is the port and the bridge. The verifier compares a Lean proof with a Lean statement. It does not read the 166-page manuscript, some of whose estimates differ from those of the formal proof (Section 10.2). It does not judge whether the formal statements express Fefferman's C and D; for that the reader has Section 9.2. And it says nothing about A or B.

# 12. A second claim: blow-up without a force

## 12.1 The claim and its three links

The preprint *Finite-time blow-up for the Navier–Stokes equations* by Levent Alpöge and Tristan Buckmaster, 79 pages dated 20 November 2026, concerns equation (1) with \(f=0\). On \(\mathbb R^3\) it claims a smooth, divergence-free, compactly supported initial velocity whose solution has bounded energy and becomes singular in finite time. On \(\mathbb T^3\) it claims the same from a smooth, divergence-free periodic velocity (**claimed**) [@AB2026, abstract and Theorem 1.1, pp. 1–3]. The authors say that they used AI models throughout, and that a first draft of the paper was made from an initial Lean proof [@AB2026, §1.6, p. 10]. The argument has three links.

1. **From a profile to blow-up** (Theorem 1.1, p. 3). If the unforced equations have one solution of a special repeating form, then there are smooth data as above whose solutions blow up.
2. **From a certificate to a profile** (Theorem 7.1, p. 35, with Proposition B.14, pp. 49, 69–70). Theorem 7.1 turns a certificate into such a repeating solution; a certificate includes estimates that must hold for every perturbation (p. 3). Proposition B.14 derives these from a list of explicit conditions on finitely many functions and numbers.
3. **The certificate** (p. 4). The authors state that they have found data that satisfy the conditions, and have verified this by a rigorous computation.

The first two links are theorems with written proofs, except that two propositions used in the second, B.1 and B.4, are proved only in the Lean package (p. 49; Section 12.6). The third is a statement about one specific set of data. All three are **claimed**; Section 12.6 says which of them can be examined now.

## 12.2 The claim against the four alternatives

By Section 2, blow-up without a force would disprove A and B, and hence prove C and D. The abstract says the same. One step lies in between. The theorem produces a solution that becomes singular, whereas the alternatives speak of every global competitor with the same data. The paper does not write this step out. The notes on its Lean package name the uniqueness results that supply it and say that the formal proof contains it [@ABLean2026, lean/README.md; @Tao2013].

The package states its conclusions in the form that is needed. `BreakdownOnSpace` says that for every viscosity there is a smooth, compactly supported, divergence-free \(u_0\) for which the unforced equations have no global smooth solution with bounded energy. `BreakdownOnTorus` says that for every viscosity there is a smooth, divergence-free, periodic \(u_0\) for which they have no global smooth solution with periodic velocity, whatever the pressure [@ABLean2026, lean/Challenge.lean, lines 26–45]. We proved in Lean that
\[
\begin{aligned}
\texttt{BreakdownOnSpace}&\Longrightarrow \mathrm C\ \land\ \neg\mathrm A,\\
\texttt{BreakdownOnTorus}&\Longrightarrow \mathrm D\ \land\ \neg\mathrm B,
\end{aligned}
\tag{29}
\]
where A, B, C and D stand for MathDB's four formal statements (**Lean**) [@UnforcedChecks2026]. The four theorems are `space_gives_C`, `space_refutes_A`, `torus_gives_D` and `torus_refutes_B`; each depends only on the three axioms of (26). The definitions on both sides were copied from their sources. They write the divergence, the Laplacian, the pressure gradient, decay and energy in different ways, and only MathDB's requires the equation at \(t=0\); the proof reconciles each difference. A control that also requires the authors' equation at \(t=0\) fails, as it should.

Where and against what (29) was checked matters. We compiled it on our own computer with Lean 4.34.1 and Mathlib revision `d13f23b7`, as one file that imports only Mathlib. In that file a script places copies of the authors' definitions, taken from `lean/Challenge.lean` at revision `ad53419d`, and copies of MathDB's definitions and four statements, taken from MathDB's statement files at revision `a112aa39` after checking each file's recorded hash. So (29) was not checked in MathDB's environment, Lean 4.33.1 with Mathlib `0df444a3`, and not against the declarations of the authors' compiled package, which we did not build [@UnforcedChecks2026, bridge-check.json and make_bridge.py].

The implications (29) prove no breakdown. They say what is at stake: if the package's conclusions were proved without a hypothesis, all four of MathDB's statements would be settled, C and D as true with zero force, A and B as false.

## 12.3 A flow that repeats on smaller scales

Let \(T\) be the time of blow-up and \(\tau=T-t\). The scaling (10) suggests looking for a flow that has the same shape at every scale. In 1934 Leray proposed \(u=\tau^{-1/2}W(x/\sqrt\tau)\) with one fixed field \(W\) [@Leray1934]. Under natural integrability conditions the only such flow is zero (**proved**) [@NRS1996; @Tsai1998]. The next candidate lets the shape change but return to itself after a fixed change of scale, possibly rotated:
\[
u^*(x,t)=\frac1{\sqrt\tau}\,W\!\left(\log\frac T\tau,\frac x{\sqrt\tau}\right),
\qquad
W(s+S,y)=J\,W(s,J^{-1}y).
\tag{30}
\]
Here \(s=\log(T/\tau)\) is a clock that runs to infinity as \(t\uparrow T\), \(S>0\) is the period, and \(J\) is a linear isometry: a rotation, possibly composed with a reflection [@AB2026, Theorem 1.1, p. 3]. Such flows are called *discretely self-similar*. Each period multiplies the remaining time by \(e^{-S}\) and lengths by \(e^{-S/2}\). With \(\nu=1\), (30) solves the unforced equations exactly when
\[
\partial_sW+\tfrac12W+\tfrac12(y\cdot\nabla)W-\Delta W+(W\cdot\nabla)W+\nabla Q=0,
\qquad \nabla\cdot W=0,
\tag{31}
\]
for some \(Q\), by the chain rule (**proved**; a polynomial instance was also **computed**). A *profile* is a smooth, nonzero solution of (31) that is periodic in the sense of (30) and satisfies, for some constant \(C\),
\[
|W(s,y)|\leq C(1+|y|)^{-1},\qquad |\nabla W(s,y)|\leq C(1+|y|)^{-2}
\tag{32}
\]
[@AB2026, (1.2)–(1.4), p. 2].

The scales differ from those of Section 4. All three dimensions of the core \(|x|\lesssim\sqrt\tau\) shrink at the same rate, and
\[
\text{peak speed}\sim\tau^{-1/2},\qquad
\text{core energy}\sim\tau^{1/2},\qquad
\|\nabla u^*\|_{L^2(\mathbb R^3)}\sim\tau^{-1/4}.
\tag{33}
\]
The exponents are **computed**. A singularity with \(|u|\leq C/\sqrt\tau\) is called Type I. The forced construction, with peak speed \(\tau^{-1/2-h}\) in (12), grows faster than that.

The bounds (32) allow \(u^*\) to decay as slowly as \(1/|x|\), so its energy over \(\mathbb R^3\) need not be finite, although the energy in a fixed ball stays bounded. The integral of \(|u^*|^3\) over the unit ball can grow, but at most like \(\log(1/\tau)\) (**proved**; the radial integral was **computed**). The theorem of Escauriaza, Seregin and Šverák in Section 3.4 demands that the \(L^3\) norm of a finite-energy unforced solution become unbounded at a singularity, so (32) leaves room for a singularity, but not much. Other theorems narrow the search further. Type I singularities are excluded for axisymmetric flows, and when \(J\) is the identity the period cannot be arbitrarily small for a given \(C\) (**proved**) [as recalled in @AB2026, p. 5].

The computed approximate profile is consistent with these limits. It is unchanged by a rotation through \(2\pi/19\) about an axis, but it is not axisymmetric. Its vorticity is concentrated in a column along the axis and in two layers, one on each side of the plane through the centre at right angles to the axis, that are divided into nineteen spiral arms. Its period is about \(0.36\) (**claimed**) [@AB2026, p. 4 and Appendix C, pp. 70–72]. From this rounded value, one period multiplies lengths by about \(0.84\) and the remaining time by about \(0.70\) (**computed**).

## 12.4 From a profile to a finite-energy solution

Suppose that a profile is given. The flow \(u^*\) is singular at time \(T\), but its energy may be infinite, and its initial velocity does not have compact support. The preprint removes both defects by perturbation (**claimed**) [@AB2026, §1.3 and §§4–6].

In the variables of (30), follow a small disturbance of \(W\) over one period. Without the terms that involve \(W\), the norm \(\|\nabla v\|_{L^2}\) of a disturbance \(v\) shrinks at least by the factor \(e^{-S/4}\). The terms with \(W\) change this evolution by a compact operator. Spectral theory then leaves only finitely many directions in which a disturbance can fail to decay. The proof does not need to know them. It corrects the initial velocity within a finite-dimensional space of smooth, compactly supported fields, chosen so that the components in these directions die out.

The initial velocity itself is \(W(0,\cdot)\), cut off at a large radius \(r\). The cutoff is applied to a vector potential, as in (22), which keeps the divergence zero, and it changes the field by at most a multiple of \(r^{-1/2}\) in the same norm. The corrected solution \(u\), with \(T=1\), has finite energy, smooth compactly supported initial velocity, and
\[
\|\nabla u(t)\|_{L^2}\asymp(1-t)^{-1/4},
\qquad
\|\nabla(u-u^*)(t)\|_{L^2}\leq C(1-t)^{\kappa-1/4}
\tag{34}
\]
for some \(\kappa\in(0,\tfrac14)\), where \(\asymp\) means bounded above and below by constant multiples [@AB2026, Theorem 1.1, p. 3]. The difference is smaller than the solution by the factor \((1-t)^\kappa\), so \(u\) becomes singular together with \(u^*\).

On the torus the forced construction could rely on compact supports that never meet (Section 8.3). The repeating flow \(u^*\) reaches through all of space, so its periodic copies interact. The preprint works on a cell of large period \(L\), bounds the joint error of the cutoff and of this interaction by a multiple of \(L^{-1/2}\), and removes it by a further correction. A dilation then turns the period into one and the time of blow-up into \(L^{-2}\) [@AB2026, §6].

## 12.5 From a certificate to a profile

How can arithmetic prove that an exact profile exists? An elementary model shows the pattern. Let \(v\) be the unknown correction to an approximate solution that leaves a residual \(\rho\), in a complete normed space:
\[
\mathcal Lv+\mathcal B(v,v)=-\rho,\qquad
\|\mathcal L^{-1}\|\leq c,\qquad
\|\mathcal B(v,v')\|\leq b\,\|v\|\,\|v'\|.
\tag{35}
\]
Here \(\mathcal L\) is linear and invertible, and \(\mathcal B\) is bilinear. If \(4bc^2\|\rho\|<1\), there is exactly one solution with \(\|v\|\leq2c\|\rho\|\) (**proved**). Indeed the map \(v\mapsto-\mathcal L^{-1}(\rho+\mathcal B(v,v))\) sends that ball into itself, since \(c(\|\rho\|+4bc^2\|\rho\|^2)\leq2c\|\rho\|\), and it shortens distances there by a factor at most \(4bc^2\|\rho\|\). The conclusion concerns an exact solution, yet the hypothesis is an inequality between three numbers: the size of the residual, a bound for the inverse and a bound for the quadratic term. The bound for the inverse is the hard one, because it concerns the response to every disturbance, not to finitely many.

The preprint's certificate follows this pattern with several complications (**claimed**) [@AB2026, §§7.1–7.4 and Appendix B]. The period is unknown. The linearized equation is not invertible, since a shift of a profile in time is again a profile. The authors therefore add finitely many force terms with unknown coefficients, impose as many constraints, and use the free parameters of the approximate profiles to make every added coefficient vanish. A force appears inside the proof; the equation that results has none. The bound for the inverse is assembled from inequalities on the cells of a mesh.

The conditions leave little tolerance. They force the constant that plays the part of \(c\) to exceed \(98.3\), and the exact profile to lie within \(0.017\) of an approximate one in the norm \(\|\nabla\cdot\|_{L^2}\), while the approximate profile itself has norm of order \(10^4\) [@AB2026, pp. 4, 70]. We recomputed the two bounds from the constants that the paper prints (**computed**) [@UnforcedChecks2026]. Whether data exist that satisfy all the conditions is what the certificate has to show.

## 12.6 What can be checked today

The table lists the parts of the unforced claim, whether each was public on 24 December 2026, and what a reader can examine.

| Item | Public on 24 December 2026, in the records cited? | What a reader can examine |
|-----|--------|------------|
| The paper | Yes | The proof that a certificate implies blow-up. Two of its statements, Propositions B.1 and B.4, are proved only in the Lean package, and some certificate conditions are described without being written out (pp. 49, 70) |
| The Lean package | Yes | A formal version of the implication: from formal certificate conditions, which ask at least as much as the paper's and are all written out, to the breakdown statements, without the rates. Not rebuilt by the authors after their last patch; not compiled by us |
| The certificate | No; its hash is printed, with the words “will be released soon” | Nothing yet |
| The computation that verifies it | No; it is described as interval arithmetic with 128 bits of precision | Nothing yet |

The basis for the second column is dated. The certificate and the computation are not in the preprint, and not in the authors' repository, whose head on 24 December 2026 was still revision `ad53419de079eb8f95f60313473374624a348546`, at which the package was published; MathDB's status of that day calls them unavailable [@AB2026, pp. 1, 4; @ABLean2026, README; @MathDB2026]. A search of this kind cannot show that they exist nowhere. The package uses the same Lean and Mathlib versions as MathDB. Our source audit followed the imports of its final file through 2,257 modules with 601,314 lines and found no `sorry`, new `axiom` or `native_decide` in the code. Every theorem of the final file that concludes a breakdown has a hypothesis: that a profile exists, or that a certificate exists, or that given data satisfy the certificate's conditions (**computed**, by reading the source) [@UnforcedChecks2026]. The authors say that the package contains no such data, and that its latest form, after a patch to the certificate conditions, was not rebuilt when the repository was assembled [@ABLean2026, README]. We have not compiled it either, so its theorems stay **claimed** here.

The printed hash fixes the certificate in advance. When the data appear, anyone who knows how the hash was formed can confirm that they are the announced ones. A hash says nothing about whether the data satisfy the conditions. Until the certificate and a program that verifies it are public, the unforced claim has a checkable implication and a premise that only its authors can check. Figure 6 sets this chain beside that of the forced claim.

![**Figure 6 — Two chains of evidence, 24 December 2026.** Left: the forced claim, from the manuscript to MathDB's statements of C and D. Right: the unforced claim, from a certificate to all four alternatives. A dashed frame marks what is not public. Boxes labelled **claimed** rest on sources that we read; boxes labelled **Lean** are proofs that we compiled. On the right, the last box is the implication (29), proved outright; its conclusion needs every box above it.](figures/fig6-evidence.svg){width=100%}

# 13. The two claims side by side

Entries in the rows from “Force” to “Core” are **claimed** by the two sources; the exponents were **computed**. The rows below them record what exists and what we compiled.

| | With a force | Without a force |
|----|---------|---------|
| Source | OpenAI, 8 September 2026; 166 pages | Alpöge and Buckmaster, 20 November 2026; 79 pages |
| Force | Smooth, compactly supported in space and in positive time | Zero |
| Initial velocity | Zero | Smooth and compactly supported on \(\mathbb R^3\); smooth and periodic on \(\mathbb T^3\) |
| Alternatives | Proves C and D | Disproves A and B; proves C and D with \(f=0\) |
| Peak speed | \(\tau^{-1/2-h}\) | \(\tau^{-1/2}\) |
| Core | Slender, with an axisymmetric background: width \(\tau^{1/2}\), length \(\tau^{1/2-h}\); stress from pulses | All lengths \(\tau^{1/2}\); 19-fold symmetry; repeats periodically in \(\log(1/\tau)\) |
| Role of computation | No numerical certificate; the Lean proof needs no external data | Essential: the certificate |
| Formalized | C and D, without hypotheses | Lean source for the implications from a profile and from a certificate (claimed; not rebuilt after the last patch; not compiled by us) |
| Not formalized | Some estimates as the manuscript prints them (Section 10.2) | That a certificate exists |
| Compiled by us | The whole Navier–Stokes development, and our transfer to MathDB's statements | Only the implications (29) |
| Missing | A completed referee report | The certificate, its verification, and a referee report |

The two constructions answer the same difficulty in opposite ways. With a force, one may choose the flow and let the force pay for the residual; the work lies in making that payment smooth through the singular time, at every derivative order. Without a force nothing can be left over. The preprint accepts an approximate flow found by a computer and needs an exact one nearby; the work lies in bounding the response of the equations to every disturbance, with numbers.

The claims are compatible, and logically almost independent (**proved**, by the quantifiers of Section 2). If the unforced claim holds, then C and D follow from it without OpenAI's construction. If it fails, the forced claim is untouched. If the forced claim holds, nothing follows about A or B. So the forced claim, even fully accepted, would leave the regularity question for unforced flow where it was, and that question is the one the second claim addresses.

# 14. Current status and the questions that remain

On 24 December 2026 the records stand as follows.

- **C and D.** Claimed by OpenAI's manuscript, which has no completed independent referee report in the records cited here. The formal statements are proved in Lean: by OpenAI's development, which we rebuilt, and in MathDB's form by our transfer, which MathDB's verifier accepted. The November preprint also claims C and D, with zero force, as a consequence of refuting A and B.
- **A and B.** Not settled. The November preprint claims that both are false. Its implication from a certificate can be read; its certificate is not public in the records cited (Section 12.6).
- **Clay Mathematics Institute.** The problem page is labelled Active [@ClayStatus2026].
- **MathDB.** The status reads “CLAIMED SOLVED - unverified”. The summary counts two unconfirmed claims and no resolution verified by experts, and it notes that the numerical certificate of the second is unavailable [@MathDB2026].

MathDB's records thus show two verified Lean proofs of its formal statements beside a problem that it calls unverified. The two records answer different questions. The verifier asks whether a proof establishes a given formal statement. The status summary, which by its own record is generated automatically, reports that “no expert-verified resolution has been established”, and the record's verification fields for the problem are empty [@MathDB2026]. An expert's verification would include the reading of the statements and of the arguments, which the verifier does not perform.

The next steps can be named. For the unforced claim, the release of the certificate with a program that verifies it would let others test the third link; a build of the authors' Lean package would test the first two in formal form. With that build, a proof in Lean that the released data satisfy the stated conditions would settle all four of MathDB's statements through (29), once (29) is also checked on Lean 4.33.1 against the package's own declarations instead of copies of its definitions. For the forced claim, the open task is the ordinary one: experts reading the manuscript and saying whether its written argument is complete.

The preprint claims stability of its singularity up to finitely many directions in the data. Beyond that, neither claim says how typical such singularities are, what happens when the force or the data change, or how weak solutions continue after the singular time and whether they are unique. An existential statement alone answers none of these.

Fefferman gives the official conditions in six pages. For the forced claim, Sections 2–3 of the manuscript provide the mechanism and a roadmap; Sections 4–9 carry the profile and correction estimates; Section 10 supplies the force extension and the nonexistence conclusion. For the unforced claim, Section 1 of the preprint states the theorems and the ideas; Sections 4–6 pass from a profile to blow-up; Section 7 and Appendix B pass from a certificate to a profile, and Appendix C describes the computation that found the approximate one.

# Notation key {-}

These symbols are defined where used; the key gives a route back to them.

| Symbol | Meaning | Section |
|------|-----------|---|
| \(x,t;\ u,p;\ u_0,f,\nu\) | Position, time; velocity, pressure; initial velocity, force, positive viscosity | 1 |
| \(\nabla,\Delta;\ \omega=\nabla\times u\) | Spatial gradient and Laplacian; vorticity | 1, 3.4 |
| \(E(t),\ \|u\|_{L^p}\) | Kinetic energy; spatial \(p\)-norm | 1, 3.4–4 |
| \(\mathbb R^3,\mathbb T^3\) | Whole space; unit periodic cell with opposite faces identified | 2 |
| A, B; C, D | Unforced existence alternatives; breakdown alternatives (a smooth force allowed, possibly zero) | 2 |
| \(\lambda\) | Parabolic scaling factor in (10); a separate profile parameter in the smallness schedule | 4 |
| \(\tau=1-t,\ h\) | Time to the normalized singularity; sufficiently small positive profile parameter | 4 |
| \(R,L,U\) | Core radial width, axial length, leading speed scale | 4 |
| \(r,\theta,z;\ q,\eta,X\) | Cylindrical coordinates; similarity coordinates of (17) | 6.1 |
| \(A=\frac12+h,\ D=\frac12-h\) | Profile exponents in (17); distinct from alternatives A and D | 6.1 |
| \(T_{r\theta},T_{rz};\ w\otimes w,\langle\cdot\rangle\) | Stress components; tensor product, phase average | 6.2 |
| \(\varepsilon=q^h,\ \sigma_j;\ P,J_\theta,J_z\) | Small parameter, residual order in its powers; three moment defects | 7.2 |
| \(v,P\) | Competing velocity and pressure; \(P\) here differs from the moment defect | 8.2 |
| \(\phi_R,\chi_R;\ A_R,B_R\) | Spatial cutoffs; localized gradient and velocity norms | 10.2 |
| \(T;\ s=\log(T/\tau),\ y=x/\sqrt\tau\) | Blow-up time; self-similar clock and position | 12.3 |
| \(u^*;\ W,Q;\ S,J\) | Repeating flow; its profile and pressure; period and isometry | 12.3 |
| \(\mathcal L,\mathcal B;\ b,c,\rho\) | Linear and quadratic parts of the model (35); their bounds and the residual | 12.5 |

# References {-}

<div id="refs"></div>

Prepared by Yao Xu with AI assistance.
