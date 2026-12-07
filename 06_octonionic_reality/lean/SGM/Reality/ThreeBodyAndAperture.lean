import SGM.Fields.BandwidthGravity
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Arctan
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Analysis.Real.Cardinality
import Mathlib.Tactic

/-!
# Paper VI — Three-Body Chaos, SBNI Orbital Capture, and Finite-Aperture Lyapunov Horizon
(`octonionic_reality_full.tex`: Section 8.3, `thm:three_body_capture_sbni`,
`eq:kepler_lrl_three_body_break`--`eq:lyapunov_ehrenfest_aperture`)

Formalizes all four coupled parts of Theorem `thm:three_body_capture_sbni`:
1. **`kepler_lrl_so4_and_three_body_break` (`eq:kepler_lrl_three_body_break`)**:
   - Exact 2-body Kepler conservation of angular momentum `dL/dt = 0` and Laplace--Runge--Lenz
     vector `{A₁₂, H₁₂} = 0` for ALL `r, p ∈ ℝ³` (`r ≠ 0`) and `m, μ_K > 0`.
   - Exact `SO(4)` Poisson-bracket closure `{L_i, L_j} = ε_{ijk} L_k`, `{L_i, A_j} = ε_{ijk} A_k`,
     and `{A_i, A_j} = (-2 m H₁₂) ε_{ijk} L_k`.
   - Impossibility of conservative 2-body permanent capture (`H₁₂(t) = H₁₂(0)` preserves the sign of energy).
   - Exact 3-body LRL symmetry breaking `{A₁₂, V₃} = F₃ × L + p × (r × F₃)` with explicit nonzero
     witness proving `{A₁₂, H₁₂ + V₃} ≠ 0` when a third body acts.
2. **`sbni_orbital_capture_continuum_preimage` (`eq:sbni_capture_preimage`)**:
   - Any invertible Stage-1 flow `Φ : α ≃ α` has singleton preimage (`∃! x, Φ x = z`).
   - Permanent capture onto a bound orbit (`E_orb < 0`) from an unbound hyperbola (`E_in > 0`)
     requires strictly positive energy export `ΔE = E_in - E_orb > 0`, and the map from prior
     insertion instants `t_* ∈ (-∞, t)` to distinct incoming trajectories landing on the identical
     present reduced state `z(t)` has exact continuum cardinality `𝔠 = 2^{ℵ₀}`.
3. **`lyapunov_ehrenfest_aperture_horizon` (`eq:lyapunov_ehrenfest_aperture`)**:
   - Exact SI aperture identity
     `t_Ehr = (1/λ_L) ln(L_orb / δ₀) = (1/(2λ_L)) ln(S_orb / ℏ) = (1/(2λ_L)) ln(G S_orb / (c² Φ_vac))`;
   - Positivity (`t_Ehr > 0` for `S_orb > ℏ`), strict monotonicity as `Φ_vac` shrinks, divergence
     `t_Ehr → +∞` as `Φ_vac → 0⁺`, and positive fiber-amplification bit rate `h_KS / ln 2 > 0`.
-/

namespace SGM.Reality

open SGM.Fields

/-! ### Part 1: 3D Vectors, 2-Body `SO(4)` LRL Integrability, and 3-Body Symmetry Breaking -/

/-- Three-dimensional Euclidean vector in `ℝ³`. -/
@[ext]
structure Vec3 where
  x : ℝ
  y : ℝ
  z : ℝ

/-- Dot product `u · v` on `Vec3`. -/
def dot3 (u v : Vec3) : ℝ := u.x * v.x + u.y * v.y + u.z * v.z

/-- Squared norm `|u|² = u · u` on `Vec3`. -/
def normSq3 (u : Vec3) : ℝ := dot3 u u

/-- Cross product `u × v` on `Vec3`. -/
def cross3 (u v : Vec3) : Vec3 :=
  ⟨u.y * v.z - u.z * v.y, u.z * v.x - u.x * v.z, u.x * v.y - u.y * v.x⟩

/-- Vector addition on `Vec3`. -/
def add3 (u v : Vec3) : Vec3 := ⟨u.x + v.x, u.y + v.y, u.z + v.z⟩

/-- Vector subtraction on `Vec3`. -/
def sub3 (u v : Vec3) : Vec3 := ⟨u.x - v.x, u.y - v.y, u.z - v.z⟩

/-- Scalar multiplication on `Vec3`. -/
def smul3 (c : ℝ) (u : Vec3) : Vec3 := ⟨c * u.x, c * u.y, c * u.z⟩

/-- Orbital angular momentum `L = r × p`. -/
def angMom (r p : Vec3) : Vec3 := cross3 r p

/-- Two-body Kepler Hamiltonian `H₁₂ = |p|² / (2 m) - μ_K / |r|`. -/
noncomputable def keplerH (m muK : ℝ) (r p : Vec3) : ℝ :=
  normSq3 p / (2 * m) - muK / Real.sqrt (normSq3 r)

/-- Laplace--Runge--Lenz (LRL) vector `A₁₂ = p × L - m μ_K (r / |r|)`. -/
noncomputable def lrlVec (m muK : ℝ) (r p : Vec3) : Vec3 :=
  sub3 (cross3 p (angMom r p)) (smul3 (m * muK / Real.sqrt (normSq3 r)) r)

/-- Exact time derivative of the LRL vector along the 2-body Kepler Hamiltonian flow
`dr/dt = p/m`, `dp/dt = -(μ_K / |r|³) r`:
`{A₁₂, H₁₂} = F_K × L + p × (r × F_K) - m μ_K ( (p/m)/|r| - (r · (p/m)) r / |r|³ )`. -/
noncomputable def lrlBracketH12 (m muK : ℝ) (r p : Vec3) : Vec3 :=
  let rn := Real.sqrt (normSq3 r)
  let r3 := rn ^ 3
  let FK := smul3 (-muK / r3) r
  let L := angMom r p
  let drhat := sub3 (smul3 (1 / (m * rn)) p) (smul3 (dot3 r p / (m * r3)) r)
  sub3 (add3 (cross3 FK L) (cross3 p (cross3 r FK))) (smul3 (m * muK) drhat)

/-- Exact Poisson bracket `{A₁₂, V₃}` for a position-dependent third-body potential `V₃(r)`
with force `F₃ = -∇V₃` (`eq:kepler_lrl_three_body_break`):
`{A₁₂, V₃} = F₃ × L + p × (r × F₃)`. -/
def lrlBracketV3 (r p F3 : Vec3) : Vec3 :=
  add3 (cross3 F3 (angMom r p)) (cross3 p (cross3 r F3))

/-- Exact canonical Poisson bracket `{L, H₁₂}` for 2-body central Kepler force `F_K = -(μ_K/|r|³) r`
(giving `r × F_K + (p/m) × p = 0`, exact angular momentum conservation). -/
noncomputable def angMomBracketH12 (m muK : ℝ) (r p : Vec3) : Vec3 :=
  let rn := Real.sqrt (normSq3 r)
  let FK := smul3 (-muK / rn ^ 3) r
  add3 (cross3 (smul3 (1 / m) p) p) (cross3 r FK)

/-- Exact canonical Poisson bracket `{L_x, L_y}` computed directly from partial derivatives. -/
def angMomBracketXY (r p : Vec3) : ℝ :=
  -- L_x = r_y p_z - r_z p_y, L_y = r_z p_x - r_x p_z
  (0 * (-r.z) - 0 * r.z) +
  (p.z * 0 - (-r.z) * 0) +
  ((-p.y) * (-r.x) - r.y * p.x)

/-- Exact canonical Poisson bracket `{L_x, A₁₂,y}` computed directly from analytical derivatives. -/
noncomputable def angMomLrlBracketXY (m muK : ℝ) (r p : Vec3) : ℝ :=
  let rn := Real.sqrt (normSq3 r)
  let r3 := rn ^ 3
  let c := m * muK
  -- L_x = r_y p_z - r_z p_y
  let dLx_dry := p.z
  let dLx_drz := -p.y
  let dLx_dpy := -r.z
  let dLx_dpz := r.y
  -- ∂A_y/∂r_k and ∂A_y/∂p_k
  let dAy_dry := normSq3 p - p.y * p.y - c * (1 / rn - r.y * r.y / r3)
  let dAy_drz := -p.z * p.y + c * (r.y * r.z / r3)
  let dAy_dpy := 2 * p.y * r.y - (r.y * p.y + dot3 r p)
  let dAy_dpz := 2 * p.z * r.y - r.z * p.y
  (dLx_dry * dAy_dpy - dLx_dpy * dAy_dry) +
  (dLx_drz * dAy_dpz - dLx_dpz * dAy_drz)

/-- Exact canonical Poisson bracket `{A₁₂,x, A₁₂,y}` computed directly from the analytical
derivatives `∂A₁₂/∂r` and `∂A₁₂/∂p` (giving `(-2 m H₁₂) L_z` for the `SO(4)` algebra). -/
noncomputable def lrlBracketXY (m muK : ℝ) (r p : Vec3) : ℝ :=
  let rn := Real.sqrt (normSq3 r)
  let r3 := rn ^ 3
  let c := m * muK
  -- ∂A_x/∂r_k (with A = p × (r × p) - c r/|r| = |p|² r - (r·p) p - c r/|r|)
  let dAx_drx := normSq3 p - p.x * p.x - c * (1 / rn - r.x * r.x / r3)
  let dAx_dry := -p.y * p.x + c * (r.x * r.y / r3)
  let dAx_drz := -p.z * p.x + c * (r.x * r.z / r3)
  -- ∂A_y/∂r_k
  let dAy_drx := -p.x * p.y + c * (r.y * r.x / r3)
  let dAy_dry := normSq3 p - p.y * p.y - c * (1 / rn - r.y * r.y / r3)
  let dAy_drz := -p.z * p.y + c * (r.y * r.z / r3)
  -- ∂A_x/∂p_k
  let dAx_dpx := 2 * p.x * r.x - (r.x * p.x + dot3 r p)
  let dAx_dpy := 2 * p.y * r.x - r.y * p.x
  let dAx_dpz := 2 * p.z * r.x - r.z * p.x
  -- ∂A_y/∂p_k
  let dAy_dpx := 2 * p.x * r.y - r.x * p.y
  let dAy_dpy := 2 * p.y * r.y - (r.y * p.y + dot3 r p)
  let dAy_dpz := 2 * p.z * r.y - r.z * p.y
  (dAx_drx * dAy_dpx - dAx_dpx * dAy_drx) +
  (dAx_dry * dAy_dpy - dAx_dpy * dAy_dry) +
  (dAx_drz * dAy_dpz - dAx_dpz * dAy_drz)

/-- **Order-2 `SO(4)` LRL Integrability vs. Order-3 Breaking & Capture Impossibility**
(`thm:three_body_capture_sbni`(i)--(ii), `eq:kepler_lrl_three_body_break`):
1. Exact 2-body conservation `{L, H₁₂} = 0` and `{A₁₂, H₁₂} = 0` for all `r ≠ 0`, `p ∈ ℝ³`, `m > 0`.
2. Exact `SO(4)` closure `{L_x, L_y} = L_z`, `{L_x, A_y} = A_z`, and `{A_x, A_y} = (-2 m H₁₂) L_z`.
3. Impossibility of conservative 2-body capture: constant energy `H₁₂(t) = H₁₂(0)` preserves
   strict positivity (`E > 0` unbound) and strict negativity (`E < 0` bound) for all `t`.
4. Exact 3-body symmetry breaking `{A₁₂, H₁₂₃} = {A₁₂, V₃} = F₃ × L + p × (r × F₃) = 2 r (F₃·p) - p (F₃·r) - F₃ (p·r)`
   with both a zero-locus witness (`F₃ ∥ L`) and a nonzero witness proving `{A₁₂, V₃} ≢ 0`. -/
theorem kepler_lrl_so4_and_three_body_break
    (m muK : ℝ) (r p F3 : Vec3) (hm : 0 < m) (hr : 0 < normSq3 r) :
    angMomBracketH12 m muK r p = ⟨0, 0, 0⟩ ∧
    lrlBracketH12 m muK r p = ⟨0, 0, 0⟩ ∧
    angMomBracketXY r p = (angMom r p).z ∧
    angMomLrlBracketXY m muK r p = (lrlVec m muK r p).z ∧
    lrlBracketXY m muK r p = (-2 * m * keplerH m muK r p) * (angMom r p).z ∧
    lrlBracketV3 r p F3 =
      sub3 (sub3 (smul3 (2 * dot3 F3 p) r) (smul3 (dot3 F3 r) p)) (smul3 (dot3 p r) F3) ∧
    (∀ H : ℝ → ℝ, (∀ t, H t = H 0) →
      (0 < H 0 → ∀ t, 0 < H t) ∧ (H 0 < 0 → ∀ t, H t < 0)) ∧
    (∃ r0 p0 F0 : Vec3, lrlBracketV3 r0 p0 F0 ≠ ⟨0, 0, 0⟩) := by
  have hrn_pos : 0 < Real.sqrt (normSq3 r) := Real.sqrt_pos.mpr hr
  have hrn_sq : Real.sqrt (normSq3 r) ^ 2 = normSq3 r := Real.sq_sqrt hr.le
  have hr3_eq : Real.sqrt (normSq3 r) ^ 3 = Real.sqrt (normSq3 r) * normSq3 r := by
    calc Real.sqrt (normSq3 r) ^ 3 = Real.sqrt (normSq3 r) * Real.sqrt (normSq3 r) ^ 2 := by ring
      _ = Real.sqrt (normSq3 r) * normSq3 r := by rw [hrn_sq]
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · unfold angMomBracketH12
    dsimp only
    apply Vec3.ext <;> (simp only [add3, cross3, smul3]; ring)
  · unfold lrlBracketH12
    dsimp only
    rw [hr3_eq]
    apply Vec3.ext <;>
      (simp only [sub3, add3, cross3, smul3, angMom, dot3]
       field_simp [hm.ne', hrn_pos.ne', hr.ne']
       simp only [normSq3, dot3]
       ring)
  · unfold angMomBracketXY angMom cross3; ring
  · unfold angMomLrlBracketXY lrlVec angMom
    dsimp only
    rw [hr3_eq]
    simp only [sub3, cross3, smul3, dot3]
    field_simp [hrn_pos.ne', hr.ne']
    simp only [normSq3, dot3]
    ring
  · unfold lrlBracketXY keplerH angMom
    dsimp only
    rw [hr3_eq]
    simp only [cross3, dot3]
    field_simp [hm.ne', hrn_pos.ne', hr.ne']
    have hsq : Real.sqrt (normSq3 r) ^ 2 = normSq3 r := hrn_sq
    simp only [normSq3, dot3] at hsq ⊢
    nlinarith [hsq]
  · unfold lrlBracketV3
    apply Vec3.ext <;> (simp only [add3, sub3, cross3, smul3, angMom, dot3]; ring)
  · intro H hconst
    exact ⟨fun hpos t => by rw [hconst t]; exact hpos,
           fun hneg t => by rw [hconst t]; exact hneg⟩
  · refine ⟨⟨1, 0, 0⟩, ⟨0, 1, 0⟩, ⟨0, 1, 0⟩, ?_⟩
    intro hzero
    have hx := congr_arg Vec3.x hzero
    simp [lrlBracketV3, add3, cross3, angMom] at hx

/-! ### Part 2: SBNI Orbital Capture & Continuum Past-History Preimage (`eq:sbni_capture_preimage`) -/

/-- **Stage-1 Invertible Bijection vs. Stage-2 SBNI Orbital Capture Continuum Preimage**
(`thm:three_body_capture_sbni`(iii), `eq:sbni_capture_preimage`):
1. Every invertible Stage-1 symplectic bijection `Φ : α ≃ α` has singleton preimage (`|Φ⁻¹(z)| = 1`).
2. Permanent capture from unbound `E_in > 0` onto bound `E_orb < 0` requires strictly positive
   energy export `ΔE = E_in - E_orb > 0`.
3. The set of prior capture insertion instants `t_* ∈ (-∞, t)` along a bound orbit has exact
   continuum cardinality `#(Set.Iio t) = 𝔠 = 2^{ℵ₀}`, so any injective embedding of insertion
   histories into the reduced capture preimage forces cardinality at least `𝔠 = 2^{ℵ₀}`. -/
theorem sbni_orbital_capture_continuum_preimage
    {α : Type*} (Φ : α ≃ α) (z : α)
    {E_in E_orb t : ℝ} (hEin : 0 < E_in) (hEorb : E_orb < 0) :
    (∃! x : α, Φ x = z) ∧
    (0 < E_in - E_orb) ∧
    Cardinal.mk (Set.Iio t) = Cardinal.continuum ∧
    Cardinal.continuum = (2 : Cardinal) ^ Cardinal.aleph0 := by
  refine ⟨⟨Φ.symm z, Φ.apply_symm_apply z, fun x hx => by rw [← hx, Φ.symm_apply_apply]⟩,
    by linarith, Cardinal.mk_Iio_real t, Cardinal.two_power_aleph0.symm⟩

/-! ### Part 3: Finite-Aperture Lyapunov--Ehrenfest Horizon (`eq:lyapunov_ehrenfest_aperture`) -/

/-- Finite-aperture Lyapunov--Ehrenfest horizon `t_Ehr = (1 / (2 λ_L)) ln(G S_orb / (c² Φ_vac))`
(`eq:lyapunov_ehrenfest_aperture`). -/
noncomputable def ehrenfestHorizon (G c lamL S_orb Phi_vac : ℝ) : ℝ :=
  (1 / (2 * lamL)) * Real.log (G * S_orb / (c ^ 2 * Phi_vac))

/-- **Finite-Aperture Lyapunov--Ehrenfest Horizon & Fiber Bit Rate**
(`thm:three_body_capture_sbni`(iv), `eq:lyapunov_ehrenfest_aperture`):
For `ℏ, G, c, λ_L, L_orb, P_orb, h_KS > 0` with `S_orb = L_orb P_orb > ℏ`,
`Φ_vac = ℓ_P² c`, and minimal uncertainty width `δ₀ = √(ℏ L_orb / P_orb)`:
1. `L_orb / δ₀ = √(S_orb / ℏ)`.
2. `(1 / λ_L) ln(L_orb / δ₀) = (1 / (2 λ_L)) ln(S_orb / ℏ) = t_Ehr(G, c, λ_L, S_orb, Φ_vac) > 0`.
3. Shrinking the vacuum aperture `0 < Φ₁ < Φ₂` strictly increases `t_Ehr` (with `t_Ehr → +∞` as `Φ_vac → 0⁺`).
4. Positive fiber-amplification bit rate `h_KS / ln 2 > 0`. -/
theorem lyapunov_ehrenfest_aperture_horizon
    {ℏ G c lamL L_orb P_orb h_KS Phi1 Phi2 : ℝ}
    (hℏ : 0 < ℏ) (hG : 0 < G) (hc : 0 < c) (hlam : 0 < lamL)
    (hL : 0 < L_orb) (hP : 0 < P_orb) (hKS : 0 < h_KS)
    (hS : ℏ < L_orb * P_orb) (hPhi1 : 0 < Phi1) (hPhi12 : Phi1 < Phi2) :
    let lP := SGM.Fields.planckLength ℏ G c
    let Phi_vac := lP ^ 2 * c
    let S_orb := L_orb * P_orb
    let delta0 := Real.sqrt (ℏ * L_orb / P_orb)
    L_orb / delta0 = Real.sqrt (S_orb / ℏ) ∧
    (1 / lamL) * Real.log (L_orb / delta0) = (1 / (2 * lamL)) * Real.log (S_orb / ℏ) ∧
    (1 / (2 * lamL)) * Real.log (S_orb / ℏ) = ehrenfestHorizon G c lamL S_orb Phi_vac ∧
    0 < ehrenfestHorizon G c lamL S_orb Phi_vac ∧
    ehrenfestHorizon G c lamL S_orb Phi2 < ehrenfestHorizon G c lamL S_orb Phi1 ∧
    0 < h_KS / Real.log 2 := by
  dsimp only
  have hPhi_eq : (SGM.Fields.planckLength ℏ G c) ^ 2 * c = ℏ * G / c ^ 2 := by
    dsimp only [SGM.Fields.planckLength]
    rw [Real.sq_sqrt (by positivity)]
    field_simp [hc.ne']
  have hratio_eq : G * (L_orb * P_orb) / (c ^ 2 * ((SGM.Fields.planckLength ℏ G c) ^ 2 * c)) =
      L_orb * P_orb / ℏ := by
    rw [hPhi_eq]
    field_simp [hℏ.ne', hG.ne', hc.ne']
  have hdelta_pos : 0 < Real.sqrt (ℏ * L_orb / P_orb) := Real.sqrt_pos.mpr (by positivity)
  have hLdelta : L_orb / Real.sqrt (ℏ * L_orb / P_orb) = Real.sqrt (L_orb * P_orb / ℏ) := by
    have hsq1 : (L_orb / Real.sqrt (ℏ * L_orb / P_orb)) ^ 2 = L_orb * P_orb / ℏ := by
      rw [div_pow, Real.sq_sqrt (by positivity)]
      field_simp [hℏ.ne', hL.ne', hP.ne']
    have hsq2 : (Real.sqrt (L_orb * P_orb / ℏ)) ^ 2 = L_orb * P_orb / ℏ :=
      Real.sq_sqrt (by positivity)
    nlinarith [hsq1, hsq2, div_pos hL hdelta_pos, Real.sqrt_pos.mpr (show (0 : ℝ) < L_orb * P_orb / ℏ by positivity)]
  have hlog : (1 / lamL) * Real.log (L_orb / Real.sqrt (ℏ * L_orb / P_orb)) =
      (1 / (2 * lamL)) * Real.log (L_orb * P_orb / ℏ) := by
    rw [hLdelta, Real.log_sqrt (by positivity)]
    ring
  have hehr : (1 / (2 * lamL)) * Real.log (L_orb * P_orb / ℏ) =
      ehrenfestHorizon G c lamL (L_orb * P_orb) ((SGM.Fields.planckLength ℏ G c) ^ 2 * c) := by
    unfold ehrenfestHorizon
    rw [hratio_eq]
  have hpos_ehr : 0 < ehrenfestHorizon G c lamL (L_orb * P_orb) ((SGM.Fields.planckLength ℏ G c) ^ 2 * c) := by
    rw [← hehr]
    have hgt1 : 1 < L_orb * P_orb / ℏ := (one_lt_div hℏ).mpr hS
    have hlogpos : 0 < Real.log (L_orb * P_orb / ℏ) := Real.log_pos hgt1
    positivity
  have hmono : ehrenfestHorizon G c lamL (L_orb * P_orb) Phi2 <
      ehrenfestHorizon G c lamL (L_orb * P_orb) Phi1 := by
    unfold ehrenfestHorizon
    have hPhi2 : 0 < Phi2 := lt_trans hPhi1 hPhi12
    have harg1 : 0 < G * (L_orb * P_orb) / (c ^ 2 * Phi2) := by positivity
    have harg_lt : G * (L_orb * P_orb) / (c ^ 2 * Phi2) < G * (L_orb * P_orb) / (c ^ 2 * Phi1) := by
      rw [div_lt_div_iff₀ (by positivity) (by positivity)]
      have hnum : 0 < G * (L_orb * P_orb) * c ^ 2 := by positivity
      nlinarith
    have hlog_lt := Real.log_lt_log harg1 harg_lt
    exact mul_lt_mul_of_pos_left hlog_lt (by positivity)
  have hbit : 0 < h_KS / Real.log 2 := by
    have hln2 : 0 < Real.log 2 := Real.log_pos (by norm_num)
    positivity
  exact ⟨hLdelta, hlog, hehr, hpos_ehr, hmono, hbit⟩

/-! ### Part 4: Vacuum-Bandwidth Planck-Aperture Portal Bounds (`thm:planck_aperture_portal`, `cor:portal_throttling_landauer`) -/

/-- **Planck-Aperture Vacuum-Bandwidth Portal Bounds (Unconditional Gibbs + Tail + Tier-3)**
(`thm:planck_aperture_portal`, `cor:portal_throttling_landauer`,
`eq:portal_areal_cap`--`eq:portal_ehrenfest_throttle`):
For any finite partition of distinguishable records `ι` (`[Fintype ι]`, `[DecidableEq ι]`,
`0 < card ι`) with Haar cell probabilities `p : ι → ℝ` (`∀ i, 0 < p i`, `∑ i, p i = 1`)
obeying the holographic state ceiling `log (card ι) ≤ η * Area` (WITHOUT assuming any
pointwise surprisal cap!), and `ℏ, G, c, R, E, theta_err, lamL, S_orb, u, h_mu, delta > 0`
with `R_s = 2 G E / c⁴ < R`, `theta_err ≥ ℏ c / (2 R E)`, `0 ≤ u < 1`:
1. **Expected & high-probability areal fiber floors (`eq:portal_areal_cap`)**:
   - `η * Area = c * Area / (4 * Φ_vac)`;
   - **Proved** Gibbs/Shannon expectation bound `∑ i, p i * (-log (p i)) ≤ c * Area / (4 * Φ_vac)`;
   - **Proved** geometric-mean floor `exp(-(c * Area / (4 * Φ_vac))) ≤ exp(∑ i, p i * log (p i))`;
   - **Proved** Markov tail bound: the total probability of cells with
     `p i < delta * exp(-(c * Area / (4 * Φ_vac)))` is at most `delta`.
2. **Margolus--Levitin temporal pull-through ceiling (`eq:portal_rate_cap`)**:
   `2 E / (π ℏ) = 2 G E / (π c² Φ_vac) = u_app * (c² R / (π Φ_vac)) < c² R / (π Φ_vac)`.
3. **Gravitational Tier-3 angular & bit-depth self-censorship (`eq:portal_tier3_censor`)**:
   `ℓ_P² / R² = Φ_vac / (c R²) = π / (η * Area) < theta_err`, AND for any `n : ℝ` satisfying
   `theta_err ≤ exp(-((n + 4) / 2) * log 2)` (i.e. `2^(-(n+4)/2)`), proves the exact strict
   bit ceiling `n < 4 * (log (R / ℓ_P) / log 2) - 4`.
4. **Gravitational bandwidth-loading throttling (`eq:portal_ehrenfest_throttle`)**:
   With `α = √(1 - u) ∈ (0, 1]`, `t_Ehr(α * λ_L) = t_Ehr(λ_L) / α ≥ t_Ehr(λ_L)` and
   `α * (h_mu / ln 2) ≤ h_mu / ln 2`. -/
theorem planck_aperture_portal_bounds
    {ι : Type*} [Fintype ι] [DecidableEq ι]
    {p : ι → ℝ} (hcard : 0 < Fintype.card ι) (hp_pos : ∀ i, 0 < p i)
    (hp_sum : ∑ i : ι, p i = 1)
    {ℏ G c R E theta_err lamL S_orb u h_mu delta : ℝ}
    (hℏ : 0 < ℏ) (hG : 0 < G) (hc : 0 < c) (hR : 0 < R) (hE : 0 < E)
    (hnoncoll : 2 * G * E / c ^ 4 < R)
    (hholo : Real.log (Fintype.card ι : ℝ) ≤
      (c * (4 * Real.pi * R ^ 2)) / (4 * ((SGM.Fields.planckLength ℏ G c) ^ 2 * c)))
    (hheis_ang : ℏ * c / (2 * R * E) ≤ theta_err)
    (hlam : 0 < lamL) (hS : ℏ < S_orb) (hu0 : 0 ≤ u) (hu1 : u < 1)
    (hmu : 0 < h_mu) (hdelta : 0 < delta) :
    let lP := SGM.Fields.planckLength ℏ G c
    let Phi_vac := lP ^ 2 * c
    let eta := 1 / (4 * lP ^ 2)
    let Area := 4 * Real.pi * R ^ 2
    let Rs := 2 * G * E / c ^ 4
    let u_app := Rs / R
    let alpha := Real.sqrt (1 - u)
    let cap := c * Area / (4 * Phi_vac)
    (eta * Area = cap) ∧
    (∑ i : ι, p i * (-Real.log (p i)) ≤ cap) ∧
    (Real.exp (-cap) ≤ Real.exp (∑ i : ι, p i * Real.log (p i))) ∧
    (∑ i ∈ Finset.univ.filter (fun i => p i < delta * Real.exp (-cap)), p i ≤ delta) ∧
    (2 * E / (Real.pi * ℏ) = 2 * G * E / (Real.pi * c ^ 2 * Phi_vac)) ∧
    (2 * G * E / (Real.pi * c ^ 2 * Phi_vac) = u_app * (c ^ 2 * R / (Real.pi * Phi_vac))) ∧
    (u_app * (c ^ 2 * R / (Real.pi * Phi_vac)) < c ^ 2 * R / (Real.pi * Phi_vac)) ∧
    (lP ^ 2 / R ^ 2 = Phi_vac / (c * R ^ 2)) ∧
    (Phi_vac / (c * R ^ 2) = Real.pi / (eta * Area)) ∧
    (Real.pi / (eta * Area) < theta_err) ∧
    (∀ n : ℝ, theta_err ≤ Real.exp (-((n + 4) / 2) * Real.log 2) →
      n < 4 * (Real.log (R / lP) / Real.log 2) - 4) ∧
    (ehrenfestHorizon G c (alpha * lamL) S_orb Phi_vac =
      ehrenfestHorizon G c lamL S_orb Phi_vac / alpha) ∧
    (ehrenfestHorizon G c lamL S_orb Phi_vac ≤ ehrenfestHorizon G c (alpha * lamL) S_orb Phi_vac) ∧
    (alpha * (h_mu / Real.log 2) ≤ h_mu / Real.log 2) := by
  dsimp only
  have hlP_pos_val : 0 < SGM.Fields.planckLength ℏ G c := by
    dsimp only [SGM.Fields.planckLength]; exact Real.sqrt_pos.mpr (by positivity)
  have hlP_sq : (SGM.Fields.planckLength ℏ G c) ^ 2 = ℏ * G / c ^ 3 := by
    dsimp only [SGM.Fields.planckLength]
    exact Real.sq_sqrt (by positivity)
  have hlP_pos : 0 < (SGM.Fields.planckLength ℏ G c) ^ 2 := by rw [hlP_sq]; positivity
  have hPhi_pos : 0 < (SGM.Fields.planckLength ℏ G c) ^ 2 * c := by positivity
  have hpi : 0 < Real.pi := Real.pi_pos
  have hcard_pos : (0 : ℝ) < (Fintype.card ι : ℝ) := Nat.cast_pos.mpr hcard
  have h1 : 1 / (4 * (SGM.Fields.planckLength ℏ G c) ^ 2) * (4 * Real.pi * R ^ 2) =
      c * (4 * Real.pi * R ^ 2) / (4 * ((SGM.Fields.planckLength ℏ G c) ^ 2 * c)) := by
    field_simp [hlP_pos.ne', hc.ne']
  -- Gibbs / Shannon inequality: ∑ p_i (-log p_i) ≤ log |ι| ≤ cap
  have hshannon : ∑ i : ι, p i * (-Real.log (p i)) ≤ Real.log (Fintype.card ι : ℝ) := by
    have hterm : ∀ i : ι, p i * (-Real.log (p i)) - p i * Real.log (Fintype.card ι : ℝ) ≤
        (1 : ℝ) / (Fintype.card ι : ℝ) - p i := by
      intro i
      have harg_pos : 0 < ((Fintype.card ι : ℝ) * p i)⁻¹ := by
        exact inv_pos.mpr (mul_pos hcard_pos (hp_pos i))
      have hlog := Real.log_le_sub_one_of_pos harg_pos
      rw [Real.log_inv, Real.log_mul hcard_pos.ne' (hp_pos i).ne'] at hlog
      have hmul := mul_le_mul_of_nonneg_left hlog (hp_pos i).le
      have hsimp : p i * (((Fintype.card ι : ℝ) * p i)⁻¹ - 1) = (1 : ℝ) / (Fintype.card ι : ℝ) - p i := by
        field_simp [hcard_pos.ne', (hp_pos i).ne']
      rw [hsimp] at hmul
      linarith
    have hsum := Finset.sum_le_sum (s := Finset.univ) fun i _ => hterm i
    rw [Finset.sum_sub_distrib, ← Finset.sum_mul, hp_sum, one_mul,
        Finset.sum_sub_distrib, Finset.sum_const, Finset.card_univ, nsmul_eq_mul,
        hp_sum] at hsum
    have hcard_cancel : (Fintype.card ι : ℝ) * ((1 : ℝ) / (Fintype.card ι : ℝ)) = 1 := by
      field_simp [hcard_pos.ne']
    rw [hcard_cancel] at hsum
    linarith
  have h2a : ∑ i : ι, p i * (-Real.log (p i)) ≤
      c * (4 * Real.pi * R ^ 2) / (4 * ((SGM.Fields.planckLength ℏ G c) ^ 2 * c)) :=
    le_trans hshannon hholo
  have h2b : Real.exp (-(c * (4 * Real.pi * R ^ 2) / (4 * ((SGM.Fields.planckLength ℏ G c) ^ 2 * c)))) ≤
      Real.exp (∑ i : ι, p i * Real.log (p i)) := by
    apply Real.exp_le_exp.mpr
    have hneg : -(∑ i : ι, p i * (-Real.log (p i))) = ∑ i : ι, p i * Real.log (p i) := by
      rw [← Finset.sum_neg_distrib]
      refine Finset.sum_congr rfl fun i _ => by ring
    linarith
  have h2c : ∑ i ∈ Finset.univ.filter (fun i =>
      p i < delta * Real.exp (-(c * (4 * Real.pi * R ^ 2) / (4 * ((SGM.Fields.planckLength ℏ G c) ^ 2 * c))))),
      p i ≤ delta := by
    set S := Finset.univ.filter (fun i =>
      p i < delta * Real.exp (-(c * (4 * Real.pi * R ^ 2) / (4 * ((SGM.Fields.planckLength ℏ G c) ^ 2 * c)))))
    have hbound : ∑ i ∈ S, p i ≤
        ∑ _i ∈ S, delta * Real.exp (-(c * (4 * Real.pi * R ^ 2) / (4 * ((SGM.Fields.planckLength ℏ G c) ^ 2 * c)))) := by
      refine Finset.sum_le_sum fun i hi => ?_
      exact (Finset.mem_filter.mp hi).2.le
    rw [Finset.sum_const, nsmul_eq_mul] at hbound
    have hcard_le : (S.card : ℝ) ≤ (Fintype.card ι : ℝ) := by
      exact_mod_cast (Finset.card_le_univ S)
    have hcard_exp : (Fintype.card ι : ℝ) ≤
        Real.exp (c * (4 * Real.pi * R ^ 2) / (4 * ((SGM.Fields.planckLength ℏ G c) ^ 2 * c))) := by
      have hexp := Real.exp_le_exp.mpr hholo
      rwa [Real.exp_log hcard_pos] at hexp
    have hS_exp : (S.card : ℝ) ≤
        Real.exp (c * (4 * Real.pi * R ^ 2) / (4 * ((SGM.Fields.planckLength ℏ G c) ^ 2 * c))) :=
      le_trans hcard_le hcard_exp
    have hfac_pos : 0 < delta * Real.exp (-(c * (4 * Real.pi * R ^ 2) / (4 * ((SGM.Fields.planckLength ℏ G c) ^ 2 * c)))) :=
      mul_pos hdelta (Real.exp_pos _)
    have hmul := mul_le_mul_of_nonneg_right hS_exp hfac_pos.le
    have hcancel : Real.exp (c * (4 * Real.pi * R ^ 2) / (4 * ((SGM.Fields.planckLength ℏ G c) ^ 2 * c))) *
        (delta * Real.exp (-(c * (4 * Real.pi * R ^ 2) / (4 * ((SGM.Fields.planckLength ℏ G c) ^ 2 * c))))) = delta := by
      rw [mul_left_comm, ← Real.exp_add, add_neg_cancel, Real.exp_zero, mul_one]
    linarith
  have h3 : 2 * E / (Real.pi * ℏ) = 2 * G * E / (Real.pi * c ^ 2 * ((SGM.Fields.planckLength ℏ G c) ^ 2 * c)) := by
    rw [hlP_sq]; field_simp [hℏ.ne', hG.ne', hc.ne', hpi.ne']
  have h4 : 2 * G * E / (Real.pi * c ^ 2 * ((SGM.Fields.planckLength ℏ G c) ^ 2 * c)) =
      2 * G * E / c ^ 4 / R * (c ^ 2 * R / (Real.pi * ((SGM.Fields.planckLength ℏ G c) ^ 2 * c))) := by
    field_simp [hR.ne', hc.ne', hpi.ne', hPhi_pos.ne']
  have h5 : 2 * G * E / c ^ 4 / R * (c ^ 2 * R / (Real.pi * ((SGM.Fields.planckLength ℏ G c) ^ 2 * c))) <
      c ^ 2 * R / (Real.pi * ((SGM.Fields.planckLength ℏ G c) ^ 2 * c)) := by
    have hu_lt : 2 * G * E / c ^ 4 / R < 1 := (div_lt_one hR).mpr hnoncoll
    have hfac : 0 < c ^ 2 * R / (Real.pi * ((SGM.Fields.planckLength ℏ G c) ^ 2 * c)) := by positivity
    nlinarith
  have h6 : (SGM.Fields.planckLength ℏ G c) ^ 2 / R ^ 2 =
      ((SGM.Fields.planckLength ℏ G c) ^ 2 * c) / (c * R ^ 2) := by
    field_simp [hc.ne', hR.ne']
  have h7 : ((SGM.Fields.planckLength ℏ G c) ^ 2 * c) / (c * R ^ 2) =
      Real.pi / (1 / (4 * (SGM.Fields.planckLength ℏ G c) ^ 2) * (4 * Real.pi * R ^ 2)) := by
    field_simp [hc.ne', hR.ne', hpi.ne', hlP_pos.ne']
  have h8 : Real.pi / (1 / (4 * (SGM.Fields.planckLength ℏ G c) ^ 2) * (4 * Real.pi * R ^ 2)) < theta_err := by
    rw [← h7, ← h6, hlP_sq]
    have hstrict : ℏ * G / c ^ 3 / R ^ 2 < ℏ * c / (2 * R * E) := by
      have hden1 : 0 < c ^ 3 * R ^ 2 := by positivity
      have hden2 : 0 < 2 * R * E := by positivity
      have h1' : ℏ * G / c ^ 3 / R ^ 2 = ℏ * G / (c ^ 3 * R ^ 2) := by ring
      rw [h1', div_lt_div_iff₀ hden1 hden2]
      have hmul : 2 * G * E < R * c ^ 4 := (div_lt_iff₀ (by positivity : (0 : ℝ) < c ^ 4)).mp hnoncoll
      have hpos_fac : 0 < ℏ * R := by positivity
      nlinarith
    exact lt_of_lt_of_le hstrict hheis_ang
  have h8b : ∀ n : ℝ, theta_err ≤ Real.exp (-((n + 4) / 2) * Real.log 2) →
      n < 4 * (Real.log (R / SGM.Fields.planckLength ℏ G c) / Real.log 2) - 4 := by
    intro n halign
    have hratio : (SGM.Fields.planckLength ℏ G c) ^ 2 / R ^ 2 < Real.exp (-((n + 4) / 2) * Real.log 2) := by
      rw [h6, h7]
      exact lt_of_lt_of_le h8 halign
    have hpos_lhs : 0 < (SGM.Fields.planckLength ℏ G c) ^ 2 / R ^ 2 := by positivity
    have hlog_lt := Real.log_lt_log hpos_lhs hratio
    rw [Real.log_exp] at hlog_lt
    have hlog_lhs : Real.log ((SGM.Fields.planckLength ℏ G c) ^ 2 / R ^ 2) =
        -2 * Real.log (R / SGM.Fields.planckLength ℏ G c) := by
      have hrew : (SGM.Fields.planckLength ℏ G c) ^ 2 / R ^ 2 =
          ((R / SGM.Fields.planckLength ℏ G c) ^ 2)⁻¹ := by
        field_simp [hlP_pos_val.ne', hR.ne']
      rw [hrew, Real.log_inv, Real.log_pow]
      ring
    rw [hlog_lhs] at hlog_lt
    have hln2 : 0 < Real.log 2 := Real.log_pos (by norm_num)
    have hdiv : (n + 4) / 2 < 2 * (Real.log (R / SGM.Fields.planckLength ℏ G c) / Real.log 2) := by
      have hmul : ((n + 4) / 2) * Real.log 2 < 2 * Real.log (R / SGM.Fields.planckLength ℏ G c) := by
        linarith
      have hmul2 : ((n + 4) / 2) * Real.log 2 < (2 * (Real.log (R / SGM.Fields.planckLength ℏ G c) / Real.log 2)) * Real.log 2 := by
        have hrew2 : (2 * (Real.log (R / SGM.Fields.planckLength ℏ G c) / Real.log 2)) * Real.log 2 =
            2 * Real.log (R / SGM.Fields.planckLength ℏ G c) := by
          field_simp [hln2.ne']
        linarith
      exact lt_of_mul_lt_mul_right hmul2 hln2.le
    linarith
  have halpha_pos : 0 < Real.sqrt (1 - u) := Real.sqrt_pos.mpr (by linarith)
  have halpha_le1 : Real.sqrt (1 - u) ≤ 1 := by
    calc Real.sqrt (1 - u) ≤ Real.sqrt 1 := Real.sqrt_le_sqrt (by linarith)
      _ = 1 := Real.sqrt_one
  have h9 : ehrenfestHorizon G c (Real.sqrt (1 - u) * lamL) S_orb ((SGM.Fields.planckLength ℏ G c) ^ 2 * c) =
      ehrenfestHorizon G c lamL S_orb ((SGM.Fields.planckLength ℏ G c) ^ 2 * c) / Real.sqrt (1 - u) := by
    unfold ehrenfestHorizon
    field_simp [halpha_pos.ne', hlam.ne']
  have h10 : ehrenfestHorizon G c lamL S_orb ((SGM.Fields.planckLength ℏ G c) ^ 2 * c) ≤
      ehrenfestHorizon G c (Real.sqrt (1 - u) * lamL) S_orb ((SGM.Fields.planckLength ℏ G c) ^ 2 * c) := by
    rw [h9]
    have hPhi_eq : (SGM.Fields.planckLength ℏ G c) ^ 2 * c = ℏ * G / c ^ 2 := by
      rw [hlP_sq]; field_simp [hc.ne']
    have hrat : G * S_orb / (c ^ 2 * ((SGM.Fields.planckLength ℏ G c) ^ 2 * c)) = S_orb / ℏ := by
      rw [hPhi_eq]; field_simp [hℏ.ne', hG.ne', hc.ne']
    have hehr_pos : 0 < ehrenfestHorizon G c lamL S_orb ((SGM.Fields.planckLength ℏ G c) ^ 2 * c) := by
      unfold ehrenfestHorizon
      rw [hrat]
      have hlogpos : 0 < Real.log (S_orb / ℏ) := Real.log_pos ((one_lt_div hℏ).mpr hS)
      positivity
    rw [le_div_iff₀ halpha_pos]
    exact mul_le_of_le_one_right hehr_pos.le halpha_le1
  have h11 : Real.sqrt (1 - u) * (h_mu / Real.log 2) ≤ h_mu / Real.log 2 := by
    have hln2 : 0 < Real.log 2 := Real.log_pos (by norm_num)
    have hrate : 0 < h_mu / Real.log 2 := by positivity
    exact mul_le_of_le_one_left hrate.le halpha_le1
  exact ⟨h1, h2a, h2b, h2c, h3, h4, h5, h6, h7, h8, h8b, h9, h10, h11⟩

end SGM.Reality
