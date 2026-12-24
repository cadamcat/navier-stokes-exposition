/-
Copyright 2026 Yao Xu.  Released under the Apache License, Version 2.0.

What the formal conclusions of the Alpöge–Buckmaster package would give for MathDB's four
statements of problem 315852.  `Breakdown.BreakdownOnSpace` and `Breakdown.BreakdownOnTorus` are
hypotheses here: no profile and no certificate enters, and nothing below proves a breakdown.

This is the second half of a file.  `make_bridge.py` puts the definitions in front of it: `namespace
Breakdown` from the authors' statement file and `namespace Problem` from MathDB's statement modules,
both read at pinned commits.
-/

namespace UnforcedBridge

open MeasureTheory Set
open scoped ContDiff Laplacian ENNReal

abbrev E3 := EuclideanSpace ℝ (Fin 3)

/-- The two ways of writing the divergence agree. -/
theorem divergence_eq (v : E3 → E3) (x : E3) :
    Problem.divergence v x = Breakdown.divergenceAt v x := by
  unfold Problem.divergence Breakdown.divergenceAt Breakdown.unitVector
  rw [LinearMap.trace_eq_sum_inner _ (EuclideanSpace.basisFun (Fin 3) ℝ)]
  refine Finset.sum_congr rfl fun i _ => ?_
  simp [EuclideanSpace.inner_single_left]

/-- The two ways of writing the vector Laplacian agree. -/
theorem laplacian_eq (v : E3 → E3) (x : E3) :
    (Δ v) x = Breakdown.sumSecondPartialsAt v x := by
  unfold Breakdown.sumSecondPartialsAt Breakdown.unitVector
  rw [InnerProductSpace.laplacian_eq_iteratedFDeriv_orthonormalBasis v
    (EuclideanSpace.basisFun (Fin 3) ℝ)]
  simp

/-- The two ways of writing the pressure gradient agree. -/
theorem gradient_eq (p : E3 → ℝ) (x : E3) : gradient p x = Breakdown.gradientAt p x := by
  unfold Breakdown.gradientAt Breakdown.unitVector
  rw [← (EuclideanSpace.basisFun (Fin 3) ℝ).sum_repr (gradient p x)]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [EuclideanSpace.basisFun_apply, OrthonormalBasis.repr_apply_apply, EuclideanSpace.basisFun_apply,
    real_inner_comm, gradient, InnerProductSpace.toDual_symm_apply]

/-- A global smooth solution in MathDB's sense with force zero is one in the authors' sense. -/
theorem isSmoothSolution_of_mathdb {nu : ℝ} {u₀ : E3 → E3} {v : E3 → ℝ → E3} {p : E3 → ℝ → ℝ}
    (h : Problem.NavierStokesExistenceAndSmoothness nu u₀ (0 : E3 → ℝ → E3) v p) :
    Breakdown.IsSmoothSolution nu u₀ (fun t x => v x t) (fun t x => p x t) where
  smooth_velocity :=
    h.velocity_smooth.comp (contDiff_snd.prodMk contDiff_fst).contDiffOn
      fun z hz => ⟨mem_univ _, hz.1⟩
  smooth_pressure :=
    h.pressure_smooth.comp (contDiff_snd.prodMk contDiff_fst).contDiffOn
      fun z hz => ⟨mem_univ _, hz.1⟩
  initial := h.initial_condition
  momentum := by
    intro t ht x
    have e := h.navier_stokes x t ht.le
    rw [derivWithin_of_mem_nhds (Ici_mem_nhds ht), laplacian_eq, gradient_eq] at e
    simpa [Breakdown.advectionAt] using e
  incompressible := by
    intro t ht x
    rw [← divergence_eq]
    exact h.div_free x t ht.le

/-- MathDB's bounded energy gives the authors' bounded energy. -/
theorem energy_of_mathdb {nu : ℝ} {u₀ : E3 → E3} {f v : E3 → ℝ → E3} {p : E3 → ℝ → ℝ}
    (h : Problem.NavierStokesExistenceAndSmoothnessRn nu u₀ f v p) :
    ∃ C : ℝ, ∀ t ≥ 0, ∫⁻ x, ENNReal.ofReal (‖v x t‖ ^ 2) ≤ ENNReal.ofReal C := by
  obtain ⟨E, hE⟩ := h.globally_bounded_energy
  refine ⟨E, fun t ht => ?_⟩
  rw [← ofReal_integral_eq_lintegral_ofReal (h.integrable t ht).integrable_sq
    (Filter.Eventually.of_forall fun x => by positivity)]
  exact ENNReal.ofReal_le_ofReal (hE t ht).le

/-- A smooth compactly supported field satisfies the decay condition (4). -/
theorem decay_of_compactSupport {u₀ : E3 → E3} (hs : ContDiff ℝ ∞ u₀) (hc : HasCompactSupport u₀)
    (m : ℕ) (K : ℝ) : ∃ C : ℝ, ∀ x, ‖iteratedFDeriv ℝ m u₀ x‖ ≤ C / (1 + ‖x‖) ^ K := by
  have hf : Continuous (iteratedFDeriv ℝ m u₀) :=
    hs.continuous_iteratedFDeriv (by exact_mod_cast le_top)
  have hw : Continuous fun x : E3 => (1 + ‖x‖) ^ K :=
    (continuous_const.add continuous_norm).rpow_const
      fun x => Or.inl (add_pos_of_pos_of_nonneg one_pos (norm_nonneg x)).ne'
  have hc' : HasCompactSupport fun x : E3 => (1 + ‖x‖) ^ K * ‖iteratedFDeriv ℝ m u₀ x‖ :=
    HasCompactSupport.mul_left (hc.iteratedFDeriv m).norm
  obtain ⟨C, hC⟩ := (hw.mul hf.norm).bounded_above_of_compact_support hc'
  refine ⟨C, fun x => ?_⟩
  have hpos : (0 : ℝ) < (1 + ‖x‖) ^ K := by positivity
  rw [le_div_iff₀ hpos, mul_comm]
  exact (le_abs_self _).trans (hC x)

/-- The zero force satisfies (5). -/
theorem forceDecay_zero : Problem.ForceConditionDecay (0 : E3 → ℝ → E3) where
  smooth := contDiffOn_const
  decay := by
    intro m K
    refine ⟨0, fun x t _ => ?_⟩
    have : (↿(0 : E3 → ℝ → E3)) = fun _ : E3 × ℝ => (0 : E3) := rfl
    rw [this, iteratedFDerivWithin_fun_zero]
    simp

/-- The zero force satisfies (8) and (9). -/
theorem forcePeriodic_zero : Problem.ForceConditionPeriodic (0 : E3 → ℝ → E3) where
  smooth := contDiffOn_const
  isOnePeriodic := fun _ _ _ _ => rfl
  decay := by
    intro m K
    refine ⟨0, fun x t _ => ?_⟩
    have : (↿(0 : E3 → ℝ → E3)) = fun _ : E3 × ℝ => (0 : E3) := rfl
    rw [this, iteratedFDerivWithin_fun_zero]
    simp

/-- Whole space, core statement: for each viscosity a datum without a global solution, force zero. -/
theorem space_core (H : Breakdown.BreakdownOnSpace) (nu : ℝ) (hnu : nu > 0) :
    ∃ u₀ : E3 → E3, Problem.InitialVelocityConditionDecay u₀ ∧
      ¬ ∃ v p, Problem.NavierStokesExistenceAndSmoothnessRn nu u₀ (0 : E3 → ℝ → E3) v p := by
  obtain ⟨u₀, hs, hc, hd, hno⟩ := H nu hnu
  refine ⟨u₀, ⟨⟨fun x => (divergence_eq u₀ x).trans (hd x), hs⟩, decay_of_compactSupport hs hc⟩, ?_⟩
  rintro ⟨v, p, h⟩
  exact hno ⟨_, _, isSmoothSolution_of_mathdb h.toNavierStokesExistenceAndSmoothness,
    energy_of_mathdb h⟩

/-- Torus, core statement. -/
theorem torus_core (H : Breakdown.BreakdownOnTorus) (nu : ℝ) (hnu : nu > 0) :
    ∃ u₀ : E3 → E3, Problem.InitialVelocityConditionPeriodic u₀ ∧
      ¬ ∃ v p, Problem.NavierStokesExistenceAndSmoothnessPeriodic nu u₀ (0 : E3 → ℝ → E3) v p := by
  obtain ⟨u₀, hs, hper, hd, hno⟩ := H nu hnu
  refine ⟨u₀, ⟨⟨fun x => (divergence_eq u₀ x).trans (hd x), hs⟩, fun x i => hper i x⟩, ?_⟩
  rintro ⟨v, p, h⟩
  exact hno ⟨_, _, isSmoothSolution_of_mathdb h.toNavierStokesExistenceAndSmoothness,
    fun t ht i x => h.isOnePeriodic_velocity t ht x i⟩

/-- (C), with force zero. -/
theorem space_gives_C (H : Breakdown.BreakdownOnSpace) : Problem.TargetC := fun nu hnu => by
  obtain ⟨u₀, h₀, hno⟩ := space_core H nu hnu
  exact ⟨u₀, 0, h₀, forceDecay_zero, hno⟩

/-- The negation of (A). -/
theorem space_refutes_A (H : Breakdown.BreakdownOnSpace) : ¬ Problem.TargetA := fun hA => by
  obtain ⟨u₀, h₀, hno⟩ := space_core H 1 one_pos
  exact hno (hA 1 one_pos u₀ h₀)

/-- (D), with force zero. -/
theorem torus_gives_D (H : Breakdown.BreakdownOnTorus) : Problem.TargetD := fun nu hnu => by
  obtain ⟨u₀, h₀, hno⟩ := torus_core H nu hnu
  exact ⟨u₀, 0, h₀, forcePeriodic_zero, hno⟩

/-- The negation of (B). -/
theorem torus_refutes_B (H : Breakdown.BreakdownOnTorus) : ¬ Problem.TargetB := fun hB => by
  obtain ⟨u₀, h₀, hno⟩ := torus_core H 1 one_pos
  exact hno (hB 1 one_pos u₀ h₀)

end UnforcedBridge

#print axioms UnforcedBridge.space_gives_C
#print axioms UnforcedBridge.space_refutes_A
#print axioms UnforcedBridge.torus_gives_D
#print axioms UnforcedBridge.torus_refutes_B
