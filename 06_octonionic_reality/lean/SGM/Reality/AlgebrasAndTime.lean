import SGM.Algebra.BimoduleOctonions
import SGM.Particle.SevenFrontiers
import SGM.Particle.Octonionic7D
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Analysis.SpecialFunctions.Pow.Deriv
import Mathlib.Analysis.Real.Sqrt
import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus
import Mathlib.Tactic

/-!
# Paper VI — Algebras, Quaternionic Time, S⁶ Projection, and Fiber Arrow
(`octonionic_reality_full.tex`: Sections 2--4, `eq:fano_triples`--`eq:no_backward_influence`)

Formalizes the core algebraic, geometric, and partial-order results on the canonical
Fano octonions `SGM.Algebra.Oct`, sedenion Cayley--Dickson doubling, Albert's `J3Oct`,
and the `S^6 -> S^2` Haar Beta(2, 3/2) fiber geometry:
1. **`oct_fano_associator_jacobi_and_sedenion_zd`**:
   Exact Fano associator `[e_1, e_4, e_2] = -2 e_7`, element Jacobi failure
   `[e_1, [e_2, e_4]] + [e_2, [e_4, e_1]] + [e_4, [e_1, e_2]] = -12 e_7`,
   and explicit Cayley--Dickson sedenion zero-divisor witness `x = e_3 + e_10`,
   `y = e_6 - e_15` satisfying `|x|^2 = |y|^2 = 2` yet `x * y = 0`.
2. **`quat_right_complex_vs_oct_commutant_collapse`**:
   Quaternionic right complex structure `J = -R_{e_3}` on `ℍ_0` commutes with all left
   quaternionic multiplications (`J^2 = -Id`, `[L_a, J] = 0`), contrasting with the
   octonionic commutant collapse `T = c • Id_8` and absence of any commuting complex
   structure (`SGM.Algebra.Oct.commutant_collapse`, `no_commuting_complex_structure`).
3. **`j3o_freudenthal_adjoint_and_e6_boost`**:
   Freudenthal adjoint `X^# = X^2 - tr(X) X + S_2(X) I_3` satisfies `X ∘ X^# = det(X) I_3`
   on all 27 variables of `J_3(𝕆)`, and diagonal `E_{6(-26)}` boosts `Φ_λ` preserve
   `det_{J_3}` exactly while scaling diagonal eigenvalues by `(e^{2λ}, e^{-2λ}, 1)`.
4. **`s6_beta_haar_cdf_exact`**:
   Exact `Beta(2, 3/2)` CDF `G_Beta(t) = 1 - (1 - t)^(3/2) (1 + (3/2) t)` on `[0, 1]`:
   endpoints `G_Beta(0) = 0`, `G_Beta(1) = 1`, exact derivative
   `G_Beta'(t) = (15/4) t sqrt(1 - t)` on `(0, 1)`, and positivity of the density.
5. **`quat_order_gap_and_fiber_lyapunov`**:
   Exact quaternionic order-dependence gap `|q_1 q_2 - q_2 q_1|^2 = 4 |v_1 × v_2|^2`,
   nested fiber-restriction monotonicity `F_k ⊆ F_{k-1}`, and non-positive Lyapunov
   fiber entropy change `ΔS_fib = log(μ_k / μ_{k-1}) ≤ 0`.
-/

namespace SGM.Reality

open SGM.Algebra SGM.Particle

/-! ### Part 0: Shared Component `@[simp]` Lemmas for `J3Oct` -/

@[simp] lemma j3_zero_d1 : (0 : J3Oct).d1 = 0 := rfl
@[simp] lemma j3_zero_d2 : (0 : J3Oct).d2 = 0 := rfl
@[simp] lemma j3_zero_d3 : (0 : J3Oct).d3 = 0 := rfl
@[simp] lemma j3_zero_x1 : (0 : J3Oct).x1 = 0 := rfl
@[simp] lemma j3_zero_x2 : (0 : J3Oct).x2 = 0 := rfl
@[simp] lemma j3_zero_x3 : (0 : J3Oct).x3 = 0 := rfl

@[simp] lemma j3_one_d1 : (1 : J3Oct).d1 = 1 := rfl
@[simp] lemma j3_one_d2 : (1 : J3Oct).d2 = 1 := rfl
@[simp] lemma j3_one_d3 : (1 : J3Oct).d3 = 1 := rfl
@[simp] lemma j3_one_x1 : (1 : J3Oct).x1 = 0 := rfl
@[simp] lemma j3_one_x2 : (1 : J3Oct).x2 = 0 := rfl
@[simp] lemma j3_one_x3 : (1 : J3Oct).x3 = 0 := rfl

@[simp] lemma j3_add_d1 (X Y : J3Oct) : (X + Y).d1 = X.d1 + Y.d1 := rfl
@[simp] lemma j3_add_d2 (X Y : J3Oct) : (X + Y).d2 = X.d2 + Y.d2 := rfl
@[simp] lemma j3_add_d3 (X Y : J3Oct) : (X + Y).d3 = X.d3 + Y.d3 := rfl
@[simp] lemma j3_add_x1 (X Y : J3Oct) : (X + Y).x1 = X.x1 + Y.x1 := rfl
@[simp] lemma j3_add_x2 (X Y : J3Oct) : (X + Y).x2 = X.x2 + Y.x2 := rfl
@[simp] lemma j3_add_x3 (X Y : J3Oct) : (X + Y).x3 = X.x3 + Y.x3 := rfl

@[simp] lemma j3_sub_d1 (X Y : J3Oct) : (X - Y).d1 = X.d1 - Y.d1 := rfl
@[simp] lemma j3_sub_d2 (X Y : J3Oct) : (X - Y).d2 = X.d2 - Y.d2 := rfl
@[simp] lemma j3_sub_d3 (X Y : J3Oct) : (X - Y).d3 = X.d3 - Y.d3 := rfl
@[simp] lemma j3_sub_x1 (X Y : J3Oct) : (X - Y).x1 = X.x1 - Y.x1 := rfl
@[simp] lemma j3_sub_x2 (X Y : J3Oct) : (X - Y).x2 = X.x2 - Y.x2 := rfl
@[simp] lemma j3_sub_x3 (X Y : J3Oct) : (X - Y).x3 = X.x3 - Y.x3 := rfl

@[simp] lemma j3_neg_d1 (X : J3Oct) : (-X).d1 = -X.d1 := rfl
@[simp] lemma j3_neg_d2 (X : J3Oct) : (-X).d2 = -X.d2 := rfl
@[simp] lemma j3_neg_d3 (X : J3Oct) : (-X).d3 = -X.d3 := rfl
@[simp] lemma j3_neg_x1 (X : J3Oct) : (-X).x1 = -X.x1 := rfl
@[simp] lemma j3_neg_x2 (X : J3Oct) : (-X).x2 = -X.x2 := rfl
@[simp] lemma j3_neg_x3 (X : J3Oct) : (-X).x3 = -X.x3 := rfl

@[simp] lemma j3_smul_d1 (r : ℝ) (X : J3Oct) : (r • X).d1 = r * X.d1 := rfl
@[simp] lemma j3_smul_d2 (r : ℝ) (X : J3Oct) : (r • X).d2 = r * X.d2 := rfl
@[simp] lemma j3_smul_d3 (r : ℝ) (X : J3Oct) : (r • X).d3 = r * X.d3 := rfl
@[simp] lemma j3_smul_x1 (r : ℝ) (X : J3Oct) : (r • X).x1 = r • X.x1 := rfl
@[simp] lemma j3_smul_x2 (r : ℝ) (X : J3Oct) : (r • X).x2 = r • X.x2 := rfl
@[simp] lemma j3_smul_x3 (r : ℝ) (X : J3Oct) : (r • X).x3 = r • X.x3 := rfl

lemma oct_mul_add_right (a b c : Oct) : a * (b + c) = a * b + a * c := by
  ext <;> simp <;> ring

lemma oct_mul_add_left (a b c : Oct) : (a + b) * c = a * c + b * c := by
  ext <;> simp <;> ring

lemma oct_mul_sub_right (a b c : Oct) : a * (b - c) = a * b - a * c := by
  ext <;> simp <;> ring

lemma oct_mul_sub_left (a b c : Oct) : (a - b) * c = a * c - b * c := by
  ext <;> simp <;> ring

lemma oct_mul_smul_right (r : ℝ) (a b : Oct) : a * (r • b) = r • (a * b) := by
  ext <;> simp <;> ring

lemma oct_mul_smul_left (r : ℝ) (a b : Oct) : (r • a) * b = r • (a * b) := by
  ext <;> simp <;> ring

lemma oct_conj_add (a b : Oct) : octConj (a + b) = octConj a + octConj b := by
  ext <;> simp [octConj] <;> ring

lemma oct_conj_sub (a b : Oct) : octConj (a - b) = octConj a - octConj b := by
  ext <;> simp [octConj] <;> ring

lemma oct_conj_smul (r : ℝ) (a : Oct) : octConj (r • a) = r • octConj a := by
  ext <;> simp [octConj]

lemma j3_mul_add_right (X Y Z : J3Oct) :
    J3Oct.jMul X (Y + Z) = J3Oct.jMul X Y + J3Oct.jMul X Z := by
  apply J3Oct.ext
  · simp [J3Oct.jMul, octDot]; ring
  · simp [J3Oct.jMul, octDot]; ring
  · simp [J3Oct.jMul, octDot]; ring
  · simp only [J3Oct.jMul, j3_add_d1, j3_add_d2, j3_add_d3, j3_add_x1, j3_add_x2, j3_add_x3,
      oct_conj_add, oct_mul_add_left, oct_mul_add_right]
    ext <;> simp <;> ring
  · simp only [J3Oct.jMul, j3_add_d1, j3_add_d2, j3_add_d3, j3_add_x1, j3_add_x2, j3_add_x3,
      oct_conj_add, oct_mul_add_left, oct_mul_add_right]
    ext <;> simp <;> ring
  · simp only [J3Oct.jMul, j3_add_d1, j3_add_d2, j3_add_d3, j3_add_x1, j3_add_x2, j3_add_x3,
      oct_conj_add, oct_mul_add_left, oct_mul_add_right]
    ext <;> simp <;> ring

lemma j3_mul_sub_right (X Y Z : J3Oct) :
    J3Oct.jMul X (Y - Z) = J3Oct.jMul X Y - J3Oct.jMul X Z := by
  apply J3Oct.ext
  · simp [J3Oct.jMul, octDot]; ring
  · simp [J3Oct.jMul, octDot]; ring
  · simp [J3Oct.jMul, octDot]; ring
  · simp only [J3Oct.jMul, j3_sub_d1, j3_sub_d2, j3_sub_d3, j3_sub_x1, j3_sub_x2, j3_sub_x3,
      oct_mul_sub_right]
    ext <;> simp <;> ring
  · simp only [J3Oct.jMul, j3_sub_d1, j3_sub_d2, j3_sub_d3, j3_sub_x1, j3_sub_x2, j3_sub_x3,
      oct_mul_sub_right]
    ext <;> simp <;> ring
  · simp only [J3Oct.jMul, j3_sub_d1, j3_sub_d2, j3_sub_d3, j3_sub_x1, j3_sub_x2, j3_sub_x3,
      oct_mul_sub_right]
    ext <;> simp <;> ring

lemma j3_mul_smul_right (r : ℝ) (X Y : J3Oct) :
    J3Oct.jMul X (r • Y) = r • J3Oct.jMul X Y := by
  apply J3Oct.ext
  · simp [J3Oct.jMul, octDot]; ring
  · simp [J3Oct.jMul, octDot]; ring
  · simp [J3Oct.jMul, octDot]; ring
  · simp only [J3Oct.jMul, j3_smul_d1, j3_smul_d2, j3_smul_d3, j3_smul_x1, j3_smul_x2, j3_smul_x3,
      oct_mul_smul_left, oct_mul_smul_right]
    ext <;> simp <;> ring
  · simp only [J3Oct.jMul, j3_smul_d1, j3_smul_d2, j3_smul_d3, j3_smul_x1, j3_smul_x2, j3_smul_x3,
      oct_mul_smul_left, oct_mul_smul_right]
    ext <;> simp <;> ring
  · simp only [J3Oct.jMul, j3_smul_d1, j3_smul_d2, j3_smul_d3, j3_smul_x1, j3_smul_x2, j3_smul_x3,
      oct_mul_smul_left, oct_mul_smul_right]
    ext <;> simp <;> ring

lemma j3_mul_one_right (X : J3Oct) : J3Oct.jMul X (1 : J3Oct) = X := by
  apply J3Oct.ext
  · simp [J3Oct.jMul, octDot]
  · simp [J3Oct.jMul, octDot]
  · simp [J3Oct.jMul, octDot]
  · ext <;> simp [J3Oct.jMul, octConj] <;> ring
  · ext <;> simp [J3Oct.jMul, octConj] <;> ring
  · ext <;> simp [J3Oct.jMul, octConj] <;> ring

lemma j3_mul_comm (X Y : J3Oct) : J3Oct.jMul X Y = J3Oct.jMul Y X := by
  apply J3Oct.ext
  · simp [J3Oct.jMul, octDot]; ring
  · simp [J3Oct.jMul, octDot]; ring
  · simp [J3Oct.jMul, octDot]; ring
  · simp only [J3Oct.jMul, oct_conj_add]
    ext <;> simp only [Oct.add_c0, Oct.add_c1, Oct.add_c2, Oct.add_c3,
      Oct.add_c4, Oct.add_c5, Oct.add_c6, Oct.add_c7,
      Oct.smul_c0, Oct.smul_c1, Oct.smul_c2, Oct.smul_c3,
      Oct.smul_c4, Oct.smul_c5, Oct.smul_c6, Oct.smul_c7] <;> ring
  · simp only [J3Oct.jMul, oct_conj_add]
    ext <;> simp only [Oct.add_c0, Oct.add_c1, Oct.add_c2, Oct.add_c3,
      Oct.add_c4, Oct.add_c5, Oct.add_c6, Oct.add_c7,
      Oct.smul_c0, Oct.smul_c1, Oct.smul_c2, Oct.smul_c3,
      Oct.smul_c4, Oct.smul_c5, Oct.smul_c6, Oct.smul_c7] <;> ring
  · simp only [J3Oct.jMul, oct_conj_add]
    ext <;> simp only [Oct.add_c0, Oct.add_c1, Oct.add_c2, Oct.add_c3,
      Oct.add_c4, Oct.add_c5, Oct.add_c6, Oct.add_c7,
      Oct.smul_c0, Oct.smul_c1, Oct.smul_c2, Oct.smul_c3,
      Oct.smul_c4, Oct.smul_c5, Oct.smul_c6, Oct.smul_c7] <;> ring

lemma j3_mul_self (X : J3Oct) : J3Oct.jMul X X = J3Oct.jSq X := by
  apply J3Oct.ext
  · simp [J3Oct.jMul, J3Oct.jSq, octDot, Oct.normSq]; ring
  · simp [J3Oct.jMul, J3Oct.jSq, octDot, Oct.normSq]; ring
  · simp [J3Oct.jMul, J3Oct.jSq, octDot, Oct.normSq]; ring
  · ext <;> simp [J3Oct.jMul, J3Oct.jSq, octConj] <;> ring
  · ext <;> simp [J3Oct.jMul, J3Oct.jSq, octConj] <;> ring
  · ext <;> simp [J3Oct.jMul, J3Oct.jSq, octConj] <;> ring

/-! ### Part 1: Canonical Fano Associator, Jacobi Failure, and Sedenion Zero Divisors -/

/-- Cayley--Dickson sedenion `𝕊_16 = 𝕆 ⊕ 𝕆`, with multiplication
`(a, b) * (c, d) = (a c - d̄ b, d a + b c̄)`. -/
@[ext]
structure Sedenion where
  lo : Oct
  hi : Oct

/-- Cayley--Dickson sedenion multiplication `(a, b) * (c, d) = (a c - d̄ b, d a + b c̄)`. -/
def sedMul (x y : Sedenion) : Sedenion :=
  ⟨x.lo * y.lo - octConj y.hi * x.hi, y.hi * x.lo + x.hi * octConj y.lo⟩

/-- Euclidean squared norm on `𝕊_16`: `|x|^2 = |x.lo|^2 + |x.hi|^2`. -/
def sedNormSq (x : Sedenion) : ℝ := Oct.normSq x.lo + Oct.normSq x.hi

/-- Explicit sedenion zero-divisor witness `x = e_3 + e_10 = (e_3, e_2)` and
`y = e_6 - e_15 = (e_6, -e_7)` (since `e_{8+k} = (0, e_k)`). -/
def sedWitnessX : Sedenion := ⟨Oct.oe3, Oct.oe2⟩
def sedWitnessY : Sedenion := ⟨Oct.oe6, -Oct.oe7⟩

/-- **Canonical Fano Associator, Element Jacobi Failure, and Sedenion Zero-Divisor Witness**
(`eq:fano_triples`, `eq:concrete_associator`, `eq:oct_jacobi_fail`, `ax:O1`):
1. `[e_1, e_4, e_2] = -2 e_7 ≠ 0`.
2. Element Jacobi sum `[e_1, [e_2, e_4]] + [e_2, [e_4, e_1]] + [e_4, [e_1, e_2]] = -12 e_7 ≠ 0`.
3. In Cayley--Dickson `𝕊_16`, `x = e_3 + e_10` and `y = e_6 - e_15` satisfy
   `|x|^2 = 2`, `|y|^2 = 2`, and `x * y = 0` (`|x * y|^2 = 0 ≠ 4 = |x|^2 |y|^2`). -/
theorem oct_fano_associator_jacobi_and_sedenion_zd :
    Oct.assoc Oct.oe1 Oct.oe4 Oct.oe2 = (-2 : ℝ) • Oct.oe7 ∧
    Oct.comm Oct.oe1 (Oct.comm Oct.oe2 Oct.oe4) +
      Oct.comm Oct.oe2 (Oct.comm Oct.oe4 Oct.oe1) +
      Oct.comm Oct.oe4 (Oct.comm Oct.oe1 Oct.oe2) = (-12 : ℝ) • Oct.oe7 ∧
    sedNormSq sedWitnessX = 2 ∧
    sedNormSq sedWitnessY = 2 ∧
    sedMul sedWitnessX sedWitnessY = ⟨0, 0⟩ ∧
    sedNormSq (sedMul sedWitnessX sedWitnessY) ≠ sedNormSq sedWitnessX * sedNormSq sedWitnessY := by
  have hxy : sedMul sedWitnessX sedWitnessY = ⟨0, 0⟩ := by
    apply Sedenion.ext <;>
      (ext <;> simp [sedMul, sedWitnessX, sedWitnessY, octConj, Oct.oe2, Oct.oe3, Oct.oe6, Oct.oe7])
  refine ⟨Oct.assoc_e1_e4_e2, ?_, ?_, ?_, hxy, ?_⟩
  · ext <;> simp [Oct.comm, Oct.oe1, Oct.oe2, Oct.oe4, Oct.oe7]; norm_num
  · simp [sedNormSq, sedWitnessX, Oct.normSq, Oct.oe3, Oct.oe2]; norm_num
  · simp [sedNormSq, sedWitnessY, Oct.normSq, Oct.oe6, Oct.oe7]; norm_num
  · rw [hxy]
    simp [sedNormSq, sedWitnessX, sedWitnessY, Oct.normSq, Oct.oe2, Oct.oe3, Oct.oe6, Oct.oe7]

/-! ### Part 2: Quaternionic Right Complex Structure vs. Octonionic Commutant Collapse -/

/-- Right complex structure `J_q(ψ) = -ψ * e_3` on `Quat` (`eq:time_complex_J`). -/
def quatJ (ψ : Quat) : Quat := -(ψ * e3)

/-- **Associative Quaternionic Complex Structure vs. Octonionic Commutant Collapse**
(`prop:time_forces_complex`, `thm:oct_atemporality`, `eq:time_complex_J`, `eq:commutant_collapse`):
1. On `ℍ_0`, `J(ψ) = -ψ e_3` obeys `J(J(ψ)) = -ψ` and commutes with every left multiplication
   `L_a(ψ) = a * ψ`.
2. On `𝕆`, any linear map commuting with all left multiplications collapses to `c • Id_8`,
   so no linear operator `J` with `J^2 = -Id_8` commutes with all left octonion multiplications. -/
theorem quat_right_complex_vs_oct_commutant_collapse :
    (∀ ψ : Quat, quatJ (quatJ ψ) = -ψ) ∧
    (∀ a ψ : Quat, a * quatJ ψ = quatJ (a * ψ)) ∧
    (∀ T : Oct →ₗ[ℝ] Oct,
      (∀ u x : Oct, T (u * x) = u * T x) → ∃ c : ℝ, ∀ x : Oct, T x = c • x) ∧
    ¬ ∃ J : Oct →ₗ[ℝ] Oct,
      (∀ u : Oct, J.comp (Oct.L u) = (Oct.L u).comp J) ∧ J.comp J = -LinearMap.id := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro ψ
    apply QuaternionAlgebra.ext <;> simp [quatJ, e3]
  · intro a ψ
    apply QuaternionAlgebra.ext <;> simp [quatJ, e3] <;> ring
  · intro T hT
    have hcomp : ∀ u : Oct, T.comp (Oct.L u) = (Oct.L u).comp T := by
      intro u; apply LinearMap.ext; intro x; exact hT u x
    rcases (Oct.commutant_collapse T).mp hcomp with ⟨c, hc⟩
    exact ⟨c, fun x => by simpa using congr_arg (fun f : Oct →ₗ[ℝ] Oct => f x) hc⟩
  · rintro ⟨J, hcomm, hsq⟩
    exact Oct.no_commuting_complex_structure ⟨J, hsq, hcomm⟩

/-! ### Part 3: Freudenthal Adjoint and Diagonal E₆(-26) Cubic-Determinant Boosts -/

/-- Freudenthal adjoint `X^# = X² - tr(X) X + S₂(X) I₃` on `J₃(𝕆)` (`eq:freudenthal_sharp`). -/
def freudSharp (X : J3Oct) : J3Oct :=
  J3Oct.jSq X - J3Oct.tr X • X + J3Oct.quadInv X • (1 : J3Oct)

/-- Diagonal `E₆(-26)` boost `Φ_λ` scaling `(d1, d2, d3, x1, x2, x3)` by
`(e^{2λ}, e^{-2λ}, 1, e^{-λ}, e^{λ}, 1)` (`thm:order2_order3_engine`). -/
noncomputable def e6DiagBoost (lam : ℝ) (X : J3Oct) : J3Oct :=
  ⟨Real.exp (2 * lam) * X.d1,
   Real.exp (-2 * lam) * X.d2,
   X.d3,
   Real.exp (-lam) • X.x1,
   Real.exp lam • X.x2,
   X.x3⟩

/-- **Freudenthal Cubic Adjoint Identity & `E₆(-26)` Determinant Preservation**
(`eq:freudenthal_sharp`, `eq:freudenthal_det`, `thm:order2_order3_engine`):
1. For every `X ∈ J₃(𝕆)` (all 27 real coordinates), `X ∘ X^# = det_{J_3}(X) · I₃`.
2. For every `λ ∈ ℝ` and every `X ∈ J₃(𝕆)`, the non-compact `E₆(-26)` boost `Φ_λ`
   preserves `det_{J_3}(Φ_λ(X)) = det_{J_3}(X)` identically. -/
theorem j3o_freudenthal_adjoint_and_e6_boost (X : J3Oct) (lam : ℝ) :
    J3Oct.jMul X (freudSharp X) = J3Oct.freudDet X • (1 : J3Oct) ∧
    J3Oct.freudDet (e6DiagBoost lam X) = J3Oct.freudDet X := by
  constructor
  · have hcub := albert_j3_oct_freudenthal_cubic X
    have hlin : J3Oct.jMul X (freudSharp X) =
        J3Oct.jMul (J3Oct.jSq X) X - J3Oct.tr X • J3Oct.jSq X + J3Oct.quadInv X • X := by
      unfold freudSharp
      rw [j3_mul_add_right, j3_mul_sub_right, j3_mul_smul_right, j3_mul_smul_right,
          j3_mul_self, j3_mul_one_right, j3_mul_comm X (J3Oct.jSq X)]
    rw [hlin]
    apply J3Oct.ext
    · have h1 := congr_arg J3Oct.d1 hcub; simp at h1 ⊢; linarith
    · have h2 := congr_arg J3Oct.d2 hcub; simp at h2 ⊢; linarith
    · have h3 := congr_arg J3Oct.d3 hcub; simp at h3 ⊢; linarith
    · have h4 := congr_arg J3Oct.x1 hcub
      ext <;> [have hc := congr_arg Oct.c0 h4; have hc := congr_arg Oct.c1 h4;
               have hc := congr_arg Oct.c2 h4; have hc := congr_arg Oct.c3 h4;
               have hc := congr_arg Oct.c4 h4; have hc := congr_arg Oct.c5 h4;
               have hc := congr_arg Oct.c6 h4; have hc := congr_arg Oct.c7 h4] <;>
        (simp at hc ⊢; linarith)
    · have h5 := congr_arg J3Oct.x2 hcub
      ext <;> [have hc := congr_arg Oct.c0 h5; have hc := congr_arg Oct.c1 h5;
               have hc := congr_arg Oct.c2 h5; have hc := congr_arg Oct.c3 h5;
               have hc := congr_arg Oct.c4 h5; have hc := congr_arg Oct.c5 h5;
               have hc := congr_arg Oct.c6 h5; have hc := congr_arg Oct.c7 h5] <;>
        (simp at hc ⊢; linarith)
    · have h6 := congr_arg J3Oct.x3 hcub
      ext <;> [have hc := congr_arg Oct.c0 h6; have hc := congr_arg Oct.c1 h6;
               have hc := congr_arg Oct.c2 h6; have hc := congr_arg Oct.c3 h6;
               have hc := congr_arg Oct.c4 h6; have hc := congr_arg Oct.c5 h6;
               have hc := congr_arg Oct.c6 h6; have hc := congr_arg Oct.c7 h6] <;>
        (simp at hc ⊢; linarith)
  · have he1 : Real.exp (2 * lam) * Real.exp (-2 * lam) = 1 := by
      rw [← Real.exp_add]; simp
    have he2 : Real.exp (2 * lam) * (Real.exp (-lam)) ^ 2 = 1 := by
      rw [sq, ← Real.exp_add, ← Real.exp_add]; ring_nf; exact Real.exp_zero
    have he3 : Real.exp (-2 * lam) * (Real.exp lam) ^ 2 = 1 := by
      rw [sq, ← Real.exp_add, ← Real.exp_add]; ring_nf; exact Real.exp_zero
    have he4 : Real.exp (-lam) * Real.exp lam = 1 := by
      rw [← Real.exp_add]; simp
    have hns1 : Oct.normSq (Real.exp (-lam) • X.x1) = (Real.exp (-lam)) ^ 2 * Oct.normSq X.x1 := by
      simp [Oct.normSq]; ring
    have hns2 : Oct.normSq (Real.exp lam • X.x2) = (Real.exp lam) ^ 2 * Oct.normSq X.x2 := by
      simp [Oct.normSq]; ring
    have hmul : (Real.exp (-lam) • X.x1) * (Real.exp lam • X.x2) = X.x1 * X.x2 := by
      rw [oct_mul_smul_left, oct_mul_smul_right]
      ext <;> simp only [Oct.smul_c0, Oct.smul_c1, Oct.smul_c2, Oct.smul_c3,
        Oct.smul_c4, Oct.smul_c5, Oct.smul_c6, Oct.smul_c7] <;>
        (rw [← mul_assoc, he4, one_mul])
    simp only [J3Oct.freudDet, e6DiagBoost, hns1, hns2, hmul]
    calc Real.exp (2 * lam) * X.d1 * (Real.exp (-2 * lam) * X.d2) * X.d3 -
          Real.exp (2 * lam) * X.d1 * ((Real.exp (-lam)) ^ 2 * Oct.normSq X.x1) -
          Real.exp (-2 * lam) * X.d2 * ((Real.exp lam) ^ 2 * Oct.normSq X.x2) -
          X.d3 * Oct.normSq X.x3 + 2 * ((X.x1 * X.x2) * X.x3).c0
        = (Real.exp (2 * lam) * Real.exp (-2 * lam)) * (X.d1 * X.d2 * X.d3) -
          (Real.exp (2 * lam) * (Real.exp (-lam)) ^ 2) * (X.d1 * Oct.normSq X.x1) -
          (Real.exp (-2 * lam) * (Real.exp lam) ^ 2) * (X.d2 * Oct.normSq X.x2) -
          X.d3 * Oct.normSq X.x3 + 2 * ((X.x1 * X.x2) * X.x3).c0 := by ring
      _ = X.d1 * X.d2 * X.d3 - X.d1 * Oct.normSq X.x1 - X.d2 * Oct.normSq X.x2 -
          X.d3 * Oct.normSq X.x3 + 2 * ((X.x1 * X.x2) * X.x3).c0 := by
        rw [he1, he2, he3]; ring

/-! ### Part 4: Exact `S⁶ -> S²` Haar `Beta(2, 3/2)` CDF (`eq:haar_product_measure`, `eq:beta_cdf`) -/

/-- Exact `Beta(2, 3/2)` cumulative distribution function
`G_Beta(t) = 1 - (1 - t)^(3/2) * (1 + (3/2) t)` (`eq:beta_cdf`). -/
noncomputable def betaCDF (t : ℝ) : ℝ :=
  1 - (1 - t) * Real.sqrt (1 - t) * (1 + (3 / 2 : ℝ) * t)

/-- Exact `Beta(2, 3/2)` probability density `f_Beta(t) = (15/4) t sqrt(1 - t)`
(`eq:haar_product_measure`). -/
noncomputable def betaPDF (t : ℝ) : ℝ :=
  (15 / 4 : ℝ) * t * Real.sqrt (1 - t)

/-- **Exact `SO(7)`-Haar `Beta(2, 3/2)` CDF Properties**
(`prop:projection_geometry`, `eq:haar_product_measure`, `eq:beta_cdf`):
1. `G_Beta(0) = 0` and `G_Beta(1) = 1`.
2. For every `t ∈ (0, 1)`, `HasDerivAt G_Beta ((15/4) t sqrt(1 - t)) t`.
3. For every `t ∈ (0, 1)`, `f_Beta(t) > 0`.
4. `G_Beta` is continuous and strictly increasing on `[0, 1]`, with exact normalization
   `∫ t in (0 : ℝ)..1, f_Beta(t) = 1`. -/
theorem s6_beta_haar_cdf_exact :
    betaCDF 0 = 0 ∧
    betaCDF 1 = 1 ∧
    (∀ t : ℝ, 0 < t → t < 1 → HasDerivAt betaCDF (betaPDF t) t) ∧
    (∀ t : ℝ, 0 < t → t < 1 → 0 < betaPDF t) ∧
    ContinuousOn betaCDF (Set.Icc 0 1) ∧
    StrictMonoOn betaCDF (Set.Icc 0 1) ∧
    (∫ t in (0 : ℝ)..1, betaPDF t) = 1 := by
  have h0 : betaCDF 0 = 0 := by simp [betaCDF]
  have h1 : betaCDF 1 = 1 := by simp [betaCDF]
  have hderiv : ∀ t : ℝ, 0 < t → t < 1 → HasDerivAt betaCDF (betaPDF t) t := by
    intro t _ht0 ht1
    have h1mt : 1 - t ≠ 0 := by linarith
    have hpos : 0 < 1 - t := by linarith
    have hs_pos : 0 < Real.sqrt (1 - t) := Real.sqrt_pos.mpr hpos
    have hsq : Real.sqrt (1 - t) * Real.sqrt (1 - t) = 1 - t := Real.mul_self_sqrt hpos.le
    have hd_sub : HasDerivAt (fun x : ℝ => 1 - x) (0 - 1 : ℝ) t :=
      (hasDerivAt_const t (1 : ℝ)).sub (hasDerivAt_id t)
    have hd_sqrt : HasDerivAt (fun x : ℝ => Real.sqrt (1 - x))
        ((1 / (2 * Real.sqrt (1 - t))) * (0 - 1 : ℝ)) t :=
      HasDerivAt.comp t (Real.hasDerivAt_sqrt h1mt) hd_sub
    have hd_prod1 : HasDerivAt (fun x : ℝ => (1 - x) * Real.sqrt (1 - x))
        ((0 - 1 : ℝ) * Real.sqrt (1 - t) + (1 - t) * ((1 / (2 * Real.sqrt (1 - t))) * (0 - 1 : ℝ))) t :=
      hd_sub.mul hd_sqrt
    have hlin_c : HasDerivAt (fun x : ℝ => (3 / 2 : ℝ) * x) ((3 / 2 : ℝ) * 1) t :=
      (hasDerivAt_id t).const_mul (3 / 2 : ℝ)
    have hd_lin : HasDerivAt (fun x : ℝ => 1 + (3 / 2 : ℝ) * x) (0 + (3 / 2 : ℝ) * 1) t :=
      (hasDerivAt_const t (1 : ℝ)).add hlin_c
    have hd_prod2 : HasDerivAt (fun x : ℝ => (1 - x) * Real.sqrt (1 - x) * (1 + (3 / 2 : ℝ) * x))
        ((((0 - 1 : ℝ) * Real.sqrt (1 - t) + (1 - t) * ((1 / (2 * Real.sqrt (1 - t))) * (0 - 1 : ℝ))) *
          (1 + (3 / 2 : ℝ) * t)) +
          ((1 - t) * Real.sqrt (1 - t)) * (0 + (3 / 2 : ℝ) * 1)) t :=
      hd_prod1.mul hd_lin
    have hd_final : HasDerivAt betaCDF
        (0 - ((((0 - 1 : ℝ) * Real.sqrt (1 - t) + (1 - t) * ((1 / (2 * Real.sqrt (1 - t))) * (0 - 1 : ℝ))) *
          (1 + (3 / 2 : ℝ) * t)) +
          ((1 - t) * Real.sqrt (1 - t)) * (0 + (3 / 2 : ℝ) * 1))) t :=
      (hasDerivAt_const t (1 : ℝ)).sub hd_prod2
    convert hd_final using 1
    unfold betaPDF
    field_simp [hs_pos.ne']
    nlinarith [hsq]
  have hpdf_pos : ∀ t : ℝ, 0 < t → t < 1 → 0 < betaPDF t := by
    intro t ht0 ht1
    unfold betaPDF
    have hs : 0 < Real.sqrt (1 - t) := Real.sqrt_pos.mpr (by linarith)
    positivity
  have hcont_cdf : Continuous betaCDF := by
    unfold betaCDF
    fun_prop
  have hcont_pdf : Continuous betaPDF := by
    unfold betaPDF
    fun_prop
  have hstrict : StrictMonoOn betaCDF (Set.Icc 0 1) := by
    refine strictMonoOn_of_deriv_pos (convex_Icc (0 : ℝ) 1) hcont_cdf.continuousOn ?_
    intro x hx
    rw [interior_Icc] at hx
    rw [(hderiv x hx.1 hx.2).deriv]
    exact hpdf_pos x hx.1 hx.2
  have hint : (∫ t in (0 : ℝ)..1, betaPDF t) = 1 := by
    have hftc := intervalIntegral.integral_eq_sub_of_hasDerivAt_of_le (a := (0 : ℝ)) (b := 1)
      (by norm_num) hcont_cdf.continuousOn
      (fun x hx => hderiv x hx.1 hx.2)
      (hcont_pdf.intervalIntegrable 0 1)
    rw [hftc, h1, h0, sub_zero]
  exact ⟨h0, h1, hderiv, hpdf_pos, hcont_cdf.continuousOn, hstrict, hint⟩

/-! ### Part 5: Quaternionic Order Gap and Monotone Fiber-Restriction Lyapunov Arrow -/

/-- **Quaternionic Order-Dependence Gap & Monotone Fiber-Restriction Lyapunov Inequality**
(`thm:path_dependence_arrow`, `thm:algebraic_arrow_of_time`, `eq:quat_order_gap`, `eq:fiber_lyapunov`):
1. For any two quaternions `q1, q2` with vector parts `v1, v2`, the squared norm of their
   commutator equals `4` times the squared 3D cross-product norm:
   `|q1 q2 - q2 q1|^2 = 4 |v1 × v2|^2`, vanishing iff `v1` and `v2` are collinear.
2. For positive nested fiber measures `0 < μ_k ≤ μ_{k-1}`, the fiber entropy increment
   `ΔS_fib = log μ_k - log μ_{k-1} = log(μ_k / μ_{k-1})` satisfies `ΔS_fib ≤ 0`, with
   strict inequality `ΔS_fib < 0` whenever `μ_k < μ_{k-1}` (strict fiber restriction). -/
theorem quat_order_gap_and_fiber_lyapunov (q1 q2 : Quat) {mu_prev mu_cur : ℝ}
    (hcur : 0 < mu_cur) (hle : mu_cur ≤ mu_prev) :
    let d := q1 * q2 - q2 * q1
    let cx := q1.imJ * q2.imK - q1.imK * q2.imJ
    let cy := q1.imK * q2.imI - q1.imI * q2.imK
    let cz := q1.imI * q2.imJ - q1.imJ * q2.imI
    (d.re ^ 2 + d.imI ^ 2 + d.imJ ^ 2 + d.imK ^ 2 = 4 * (cx ^ 2 + cy ^ 2 + cz ^ 2)) ∧
    Real.log (mu_cur / mu_prev) = Real.log mu_cur - Real.log mu_prev ∧
    Real.log (mu_cur / mu_prev) ≤ 0 ∧
    (mu_cur < mu_prev → Real.log (mu_cur / mu_prev) < 0) := by
  have hprev : 0 < mu_prev := lt_of_lt_of_le hcur hle
  refine ⟨?_, Real.log_div hcur.ne' hprev.ne', ?_, ?_⟩
  · simp; ring
  · exact Real.log_nonpos (div_nonneg hcur.le hprev.le) ((div_le_one hprev).mpr hle)
  · intro hlt
    exact Real.log_neg (div_pos hcur hprev) ((div_lt_one hprev).mpr hlt)

end SGM.Reality
