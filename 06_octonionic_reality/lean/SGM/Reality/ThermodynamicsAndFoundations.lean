import SGM.Algebra.BimoduleOctonions
import SGM.Particle.Octonionic7D
import SGM.Fields.BandwidthGravity
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic

/-!
# Paper VI — Thermodynamics, Aperture Uncertainty, Bell--CHSH, and PBR/Wigner Thresholds
(`octonionic_reality_full.tex`: Sections 5--7, `eq:reeb_wolf_heat`--`eq:pbr_disjoint_fibers`)

Formalizes the core thermodynamic, vacuum-aperture, Bell--CHSH, superdeterminism,
Wigner's-friend associator, and PBR disjoint-fiber results of Paper VI:
1. **`reeb_wolf_zurek_landauer_and_monoid_entropy`**:
   Exact Reeb--Wolf heat identity `β Q_heat = -ΔS_vN + I + D_KL ≥ -ΔS_vN`,
   monoid entropy production `Σ = I + D_KL ≥ 0`, and exact Zurek--Landauer
   excess dissipation ratio `ΔQ_excess / (k_B T ln 2) = K^t - K_TM ≥ 0`.
2. **`aperture_hbar_and_heisenberg_bound`**:
   Exact aperture identity `ℏ = c^3 / (4 η G) = (c^2 / G) Φ_vac`, Robertson--Heisenberg
   lower bound `Δx Δp ≥ (c^2 / (2 G)) Φ_vac`, and classical decoupling `Φ_vac → 0`.
3. **`oct_bell_gram_associator_tsirelson_and_hall`**:
   Full symbolic octonionic Bell product `J_𝕆(a, b, Λ) = (a Λ)(Λ b)` on `S^6`:
   - Exact associator norm `|[a, Λ, Λ b]|^2 = 4 |λ_4|^2 |a ×_7 b|^2` (`eq:oct_bell_assoc`);
   - Exact CHSH Tsirelson saturation `S_CHSH = 2√2` at optimal planar angles;
   - Hall's sharp superdeterminism bound `D_TV ≥ (√2 - 1)/3 ≈ 0.138071` (`eq:hall_superdet_bound`),
     including both necessity (`2 + 6 D ≥ 2√2 → D ≥ (√2 - 1)/3`) and explicit 4-state sharpness
     (`S_CHSH = 2 + 6 D` at pairwise TV distance `D` for all `D ∈ [0, 1/3]`).
4. **`wigner_associator_and_pbr_disjoint_fibers`**:
   Exact three-body Wigner's-friend associator norm `|[a, b, w]|^2 = 4 |a ×_3 b|^2 |w|^2`
   (`eq:wigner_friend_associator`), and exact disjointness of PBR `ψ`-ontic fibers
   over distinct unit directions `s_1 ≠ s_2 ∈ S^2` (`eq:pbr_disjoint_fibers`).
-/

namespace SGM.Reality

open SGM.Algebra SGM.Particle SGM.Fields

/-! ### Part 1: Reeb--Wolf Heat, Monoid Entropy Production, and Zurek--Landauer Excess Heat -/

/-- **Reeb--Wolf Equality, Monoid Entropy Production, and Zurek--Landauer Excess Heat**
(`prop:unitary_landauer_uhlmann`, `thm:kolmogorov_landauer_unification`,
`thm:algebraic_arrow_of_time`, `eq:reeb_wolf_heat`, `eq:zurek_landauer_excess`,
`eq:entropy_production_monoid`):
Given `k_B, T > 0`, `I ≥ 0`, `D_KL ≥ 0`, and `K_TM ≤ K^t`:
1. `β Q_heat = -ΔS_vN + Σ` with `Σ = I + D_KL ≥ 0` and `β Q_heat ≥ -ΔS_vN`.
2. `(Q_3+1D - Q_min) / (k_B T ln 2) = K^t - K_TM ≥ 0`. -/
theorem reeb_wolf_zurek_landauer_and_monoid_entropy
    {kB T dS I_mut D_kl K_tm K_t : ℝ}
    (hkB : 0 < kB) (hT : 0 < T) (hI : 0 ≤ I_mut) (hD : 0 ≤ D_kl) (hK : K_tm ≤ K_t) :
    let beta := (kB * T)⁻¹
    let Q_heat := (kB * T) * (-dS + I_mut + D_kl)
    let Sigma := I_mut + D_kl
    let Q_excess := kB * T * Real.log 2 * K_t - kB * T * Real.log 2 * K_tm
    beta * Q_heat = -dS + Sigma ∧
    0 ≤ Sigma ∧
    -dS ≤ beta * Q_heat ∧
    Q_excess / (kB * T * Real.log 2) = K_t - K_tm ∧
    0 ≤ Q_excess := by
  dsimp only
  have hkBT : 0 < kB * T := mul_pos hkB hT
  have hln2 : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have hden : 0 < kB * T * Real.log 2 := mul_pos hkBT hln2
  have hq : (kB * T)⁻¹ * (kB * T * (-dS + I_mut + D_kl)) = -dS + (I_mut + D_kl) := by
    rw [inv_mul_cancel_left₀ hkBT.ne']; ring
  refine ⟨hq, by linarith, by linarith, ?_, ?_⟩
  · have hsub : kB * T * Real.log 2 * K_t - kB * T * Real.log 2 * K_tm =
        (K_t - K_tm) * (kB * T * Real.log 2) := by ring
    rw [hsub, mul_div_cancel_right₀ _ hden.ne']
  · have hsub : kB * T * Real.log 2 * K_t - kB * T * Real.log 2 * K_tm =
        (kB * T * Real.log 2) * (K_t - K_tm) := by ring
    rw [hsub]
    exact mul_nonneg hden.le (sub_nonneg.mpr hK)

/-! ### Part 2: Finite Vacuum Planck Aperture and Heisenberg Uncertainty -/

/-- **Vacuum Aperture Origin of `ℏ` and Robertson--Heisenberg Inequality**
(`prop:heisenberg_aperture`, `eq:hbar_7d_aperture`, `eq:heisenberg_aperture_bound`):
For `ℏ, G, c > 0` with `ℓ_P = √(ℏ G / c³)`, `Φ_vac = ℓ_P² c`, and `η = 1 / (4 ℓ_P²)`:
1. `ℏ = c³ / (4 η G) = (c² / G) Φ_vac`.
2. Any uncertainties `Δx, Δp` satisfying `Δx · Δp ≥ ℏ / 2` satisfy
   `Δx · Δp ≥ (c² / (2 G)) Φ_vac`. -/
theorem aperture_hbar_and_heisenberg_bound {ℏ G c dx dp : ℝ}
    (hℏ : 0 < ℏ) (hG : 0 < G) (hc : 0 < c) (hHeis : ℏ / 2 ≤ dx * dp) :
    let lP := SGM.Fields.planckLength ℏ G c
    let Phi_vac := lP ^ 2 * c
    let eta := 1 / (4 * lP ^ 2)
    ℏ = c ^ 3 / (4 * eta * G) ∧
    ℏ = (c ^ 2 / G) * Phi_vac ∧
    (c ^ 2 / (2 * G)) * Phi_vac ≤ dx * dp := by
  dsimp only
  have hlP_sq : (SGM.Fields.planckLength ℏ G c) ^ 2 = ℏ * G / c ^ 3 := by
    dsimp only [SGM.Fields.planckLength]
    exact Real.sq_sqrt (by positivity)
  have h1 : ℏ = c ^ 3 / (4 * (1 / (4 * (SGM.Fields.planckLength ℏ G c) ^ 2)) * G) := by
    rw [hlP_sq]; field_simp [hℏ.ne', hG.ne', hc.ne']
  have h2 : ℏ = c ^ 2 / G * ((SGM.Fields.planckLength ℏ G c) ^ 2 * c) := by
    rw [hlP_sq]; field_simp [hG.ne', hc.ne']
  refine ⟨h1, h2, ?_⟩
  have h3 : c ^ 2 / (2 * G) * ((SGM.Fields.planckLength ℏ G c) ^ 2 * c) = ℏ / 2 := by
    rw [hlP_sq]; field_simp [hG.ne', hc.ne']
  linarith

/-! ### Part 3: Octonionic Bell Associator Norm, Tsirelson Saturation, and Hall Bound -/

/-- **Octonionic Bell Associator Norm, CHSH Saturation at `2√2`, and Hall Superdeterminism Bound**
(`lem:oct_bell_gram`, `thm:born_bell_tsirelson`, `thm:7d_realism_uniqueness`,
`eq:oct_bell_re`, `eq:oct_bell_im`, `eq:oct_bell_assoc`, `eq:chsh_saturation`,
`eq:hall_superdet_bound`):
1. For any pure-imaginary quaternionic measurement axes `a, b ∈ Im(ℍ₀)` and any unit
   7D ontic state `Λ = λ₃ + λ₄ ∈ S⁶ ⊂ Im(𝕆)` (`|Λ|² = 1`), the octonionic Bell associator
   satisfies `|[a, Λ, Λ b]|² = 4 |λ₄|² |a ×₇ b|²` (vanishing iff `λ₄ = 0` or `a ∥ b`).
2. At optimal planar CHSH angles `(0, π/2; π/4, -π/4)`, the singlet correlator
   `E(θ) = -cos θ` attains `|E(a₀,b₀) + E(a₀,b₁) + E(a₁,b₀) - E(a₁,b₁)| = 2√2`.
3. Hall's sharp superdeterminism total-variation lower bound for reaching `2√2`:
   - Necessity: `2 + 6 D ≥ 2√2 → D ≥ (√2 - 1)/3` with `0.13807 < (√2 - 1)/3 < 0.13808`.
   - Sharpness: for every `D ∈ [0, 1/3]`, the 4-state convex mixture `p_bad = (1 - 3D)/4`,
     `p_good = (1 + D)/4` is a valid probability distribution (`p_bad ≥ 0`, `p_good ≥ 0`,
     `p_bad + 3 p_good = 1`) with exact pairwise TV distance `|p_good - p_bad| = D` and
     CHSH correlator `4 (3 p_good - p_bad) = 2 + 6 D`. -/
theorem oct_bell_gram_associator_tsirelson_and_hall
    (a b lam : Oct)
    (ha0 : a.c0 = 0) (ha4 : a.c4 = 0) (ha5 : a.c5 = 0) (ha6 : a.c6 = 0) (ha7 : a.c7 = 0)
    (hb0 : b.c0 = 0) (hb4 : b.c4 = 0) (hb5 : b.c5 = 0) (hb6 : b.c6 = 0) (hb7 : b.c7 = 0)
    (hl0 : lam.c0 = 0) (hlam1 : Oct.normSq lam = 1) :
    let lam4Sq := lam.c4 ^ 2 + lam.c5 ^ 2 + lam.c6 ^ 2 + lam.c7 ^ 2
    Oct.normSq (Oct.assoc a lam (lam * b)) = 4 * lam4Sq * Oct.normSq (octCross7 a b) ∧
    |(-Real.cos (Real.pi / 4)) + (-Real.cos (-Real.pi / 4)) +
     (-Real.cos (Real.pi / 4)) - (-Real.cos (3 * Real.pi / 4))| = 2 * Real.sqrt 2 ∧
    (∀ D : ℝ, 2 * Real.sqrt 2 ≤ 2 + 6 * D → (Real.sqrt 2 - 1) / 3 ≤ D) ∧
    ((13807 : ℝ) / 100000 < (Real.sqrt 2 - 1) / 3 ∧ (Real.sqrt 2 - 1) / 3 < (13808 : ℝ) / 100000) ∧
    (∀ D : ℝ, 0 ≤ D → D ≤ 1 / 3 →
      let p_bad := (1 - 3 * D) / 4
      let p_good := (1 + D) / 4
      0 ≤ p_bad ∧ 0 ≤ p_good ∧ p_bad + 3 * p_good = 1 ∧
      |p_good - p_bad| = D ∧ 4 * (3 * p_good - p_bad) = 2 + 6 * D) := by
  dsimp only
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · -- Use `Oct.left_alternative lam b` and `lam * lam = -1` (since `lam.c0 = 0` and `normSq lam = 1`)
    have hlam_self : lam * lam = -(1 : Oct) := by
      have hns : lam.c1 ^ 2 + lam.c2 ^ 2 + lam.c3 ^ 2 +
          lam.c4 ^ 2 + lam.c5 ^ 2 + lam.c6 ^ 2 + lam.c7 ^ 2 = 1 := by
        simpa [Oct.normSq, hl0] using hlam1
      ext
      · simp [hl0]; linarith
      · simp [hl0]; ring
      · simp [hl0]; ring
      · simp [hl0]; ring
      · simp [hl0]; ring
      · simp [hl0]; ring
      · simp [hl0]; ring
      · simp [hl0]; ring
    have hlam_sq : lam * (lam * b) = -b := by
      rw [Oct.left_alternative lam b, hlam_self]
      ext <;> simp
    have h1_one : Oct.normSq (1 : Oct) = 1 := by simp [Oct.normSq]
    have hbell := oct_bell_product_and_tsirelson_gram 1 1 a b lam
      ⟨ha0, ha4, ha5, ha6, ha7⟩ ⟨hb0, hb4, hb5, hb6, hb7⟩ hl0
      1 1 1 1 h1_one h1_one h1_one h1_one
    have h1 : ((a * lam) * (lam * b)).c0 = Oct.normSq lam * octDot a b := hbell.2.1
    have h2 : octIm ((a * lam) * (lam * b)) =
        (Oct.normSq (⟨0, 0, 0, 0, lam.c4, lam.c5, lam.c6, lam.c7⟩ : Oct) -
          Oct.normSq (⟨0, lam.c1, lam.c2, lam.c3, 0, 0, 0, 0⟩ : Oct)) • octCross7 a b +
        (2 : ℝ) • ((octCross7 a b * (⟨0, lam.c1, lam.c2, lam.c3, 0, 0, 0, 0⟩ : Oct)) *
          (⟨0, 0, 0, 0, lam.c4, lam.c5, lam.c6, lam.c7⟩ : Oct)) := hbell.2.2.2.2.1
    have hAssoc_eq : Oct.assoc a lam (lam * b) = (a * lam) * (lam * b) + a * b := by
      unfold Oct.assoc
      rw [hlam_sq]
      ext <;> simp <;> ring
    have hre_ab : (a * b).c0 = -octDot a b := by
      simp [octDot, ha0, ha4, ha5, ha6, ha7, hb0, hb4, hb5, hb6, hb7]; ring
    have hre0 : ((a * lam) * (lam * b) + a * b).c0 = 0 := by
      simp only [Oct.add_c0, h1, hlam1, one_mul, hre_ab]; ring
    set lam3 : Oct := ⟨0, lam.c1, lam.c2, lam.c3, 0, 0, 0, 0⟩
    set lam4 : Oct := ⟨0, 0, 0, 0, lam.c4, lam.c5, lam.c6, lam.c7⟩
    set w : Oct := octCross7 a b
    have hw0 : w.c0 = 0 := rfl
    have hw4 : w.c4 = 0 := by
      simp [w, octCross7, octIm, ha0, ha4, ha5, ha6, ha7, hb0, hb4, hb5, hb6, hb7]
    have hw5 : w.c5 = 0 := by
      simp [w, octCross7, octIm, ha0, ha4, ha5, ha6, ha7, hb0, hb4, hb5, hb6, hb7]
    have hw6 : w.c6 = 0 := by
      simp [w, octCross7, octIm, ha0, ha4, ha5, ha6, ha7, hb0, hb4, hb5, hb6, hb7]
    have hw7 : w.c7 = 0 := by
      simp [w, octCross7, octIm, ha0, ha4, ha5, ha6, ha7, hb0, hb4, hb5, hb6, hb7]
    have hlam34 : Oct.normSq lam3 + Oct.normSq lam4 = 1 := by
      simp only [Oct.normSq, lam3, lam4, hl0] at hlam1 ⊢
      linarith
    have hIm_sum : octIm ((a * lam) * (lam * b) + a * b) =
        (2 * Oct.normSq lam4) • w + (2 : ℝ) • ((w * lam3) * lam4) := by
      have hsplit : octIm ((a * lam) * (lam * b) + a * b) =
          octIm ((a * lam) * (lam * b)) + octIm (a * b) := by
        ext <;> simp [octIm]
      rw [hsplit, h2]
      have hc : Oct.normSq lam4 - Oct.normSq lam3 + 1 = 2 * Oct.normSq lam4 := by linarith
      change (Oct.normSq lam4 - Oct.normSq lam3) • w + (2 : ℝ) • ((w * lam3) * lam4) + w =
        (2 * Oct.normSq lam4) • w + (2 : ℝ) • ((w * lam3) * lam4)
      rw [← hc]
      ext <;> simp only [Oct.add_c0, Oct.add_c1, Oct.add_c2, Oct.add_c3,
        Oct.add_c4, Oct.add_c5, Oct.add_c6, Oct.add_c7,
        Oct.smul_c0, Oct.smul_c1, Oct.smul_c2, Oct.smul_c3,
        Oct.smul_c4, Oct.smul_c5, Oct.smul_c6, Oct.smul_c7] <;> ring
    have hperp0 : ((w * lam3) * lam4).c0 = 0 := by
      simp [lam3, lam4, hw0, hw4, hw5, hw6, hw7]
    have hperp1 : ((w * lam3) * lam4).c1 = 0 := by
      simp [lam3, lam4, hw0, hw4, hw5, hw6, hw7]
    have hperp2 : ((w * lam3) * lam4).c2 = 0 := by
      simp [lam3, lam4, hw0, hw4, hw5, hw6, hw7]
    have hperp3 : ((w * lam3) * lam4).c3 = 0 := by
      simp [lam3, lam4, hw0, hw4, hw5, hw6, hw7]
    have hns_perp : Oct.normSq ((w * lam3) * lam4) = Oct.normSq w * Oct.normSq lam3 * Oct.normSq lam4 := by
      rw [Oct.normSq_mul, Oct.normSq_mul]
    have hns_sum : Oct.normSq ((a * lam) * (lam * b) + a * b) =
        Oct.normSq (octIm ((a * lam) * (lam * b) + a * b)) := by
      simp [Oct.normSq, octIm, hre0]
    rw [hAssoc_eq, hns_sum, hIm_sum]
    have hns_orth : Oct.normSq ((2 * Oct.normSq lam4) • w + (2 : ℝ) • ((w * lam3) * lam4)) =
        (2 * Oct.normSq lam4) ^ 2 * Oct.normSq w + 4 * Oct.normSq ((w * lam3) * lam4) := by
      simp only [Oct.normSq, Oct.add_c0, Oct.add_c1, Oct.add_c2, Oct.add_c3,
        Oct.add_c4, Oct.add_c5, Oct.add_c6, Oct.add_c7,
        Oct.smul_c0, Oct.smul_c1, Oct.smul_c2, Oct.smul_c3,
        Oct.smul_c4, Oct.smul_c5, Oct.smul_c6, Oct.smul_c7,
        hw0, hw4, hw5, hw6, hw7, hperp0, hperp1, hperp2, hperp3]
      ring
    rw [hns_orth, hns_perp]
    have hlam4_eq : Oct.normSq lam4 = lam.c4 ^ 2 + lam.c5 ^ 2 + lam.c6 ^ 2 + lam.c7 ^ 2 := by
      simp [Oct.normSq, lam4]
    calc (2 * Oct.normSq lam4) ^ 2 * Oct.normSq w +
          4 * (Oct.normSq w * Oct.normSq lam3 * Oct.normSq lam4)
        = 4 * Oct.normSq lam4 * (Oct.normSq lam3 + Oct.normSq lam4) * Oct.normSq w := by ring
      _ = 4 * Oct.normSq lam4 * 1 * Oct.normSq w := by rw [hlam34]
      _ = 4 * (lam.c4 ^ 2 + lam.c5 ^ 2 + lam.c6 ^ 2 + lam.c7 ^ 2) * Oct.normSq w := by
        rw [hlam4_eq]; ring
  · have h1 : Real.cos (-Real.pi / 4) = Real.cos (Real.pi / 4) := by
      rw [neg_div, Real.cos_neg]
    have h2 : Real.cos (3 * Real.pi / 4) = -Real.cos (Real.pi / 4) := by
      have : 3 * Real.pi / 4 = Real.pi - Real.pi / 4 := by ring
      rw [this, Real.cos_pi_sub]
    rw [h1, h2, Real.cos_pi_div_four]
    have hs : 0 < Real.sqrt 2 := Real.sqrt_pos.mpr (by norm_num)
    have hval : -(Real.sqrt 2 / 2) + -(Real.sqrt 2 / 2) + -(Real.sqrt 2 / 2) - -(-(Real.sqrt 2 / 2)) =
        -(2 * Real.sqrt 2) := by ring
    rw [hval, abs_neg, abs_of_pos (by positivity)]
  · intro D hD
    linarith
  · have hsq : Real.sqrt 2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
    have hs : 0 < Real.sqrt 2 := Real.sqrt_pos.mpr (by norm_num)
    have hs_gt : (141421 : ℝ) / 100000 < Real.sqrt 2 := by nlinarith [hsq, hs]
    have hs_lt : Real.sqrt 2 < (141424 : ℝ) / 100000 := by nlinarith [hsq, hs]
    exact ⟨by linarith, by linarith⟩
  · intro D hD0 hD1
    have hdiff : (1 + D) / 4 - (1 - 3 * D) / 4 = D := by ring
    refine ⟨by linarith, by linarith, by ring, ?_, by ring⟩
    rw [hdiff, abs_of_nonneg hD0]

/-! ### Part 4: Wigner's-Friend Order-3 Associator & PBR Disjoint-Fiber Geometry -/

/-- Normalized `S⁶ \ S³_⊥ -> S²` projection `π_{ℍ₀}(Λ) = λ₃ / |λ₃|` (`eq:quat_projection`). -/
noncomputable def quatProj (lam : Oct) : Oct :=
  let n3 := Real.sqrt (lam.c1 ^ 2 + lam.c2 ^ 2 + lam.c3 ^ 2)
  ⟨0, lam.c1 / n3, lam.c2 / n3, lam.c3 / n3, 0, 0, 0, 0⟩

/-- **Wigner's-Friend Order-3 Associator Threshold & PBR Disjoint-Fiber Theorem**
(`thm:rival_models_exclusion`, `thm:einstein_hv_measurement_resolution`,
`eq:wigner_friend_associator`, `eq:pbr_disjoint_fibers`):
1. For pure-imaginary `a, b ∈ Im(ℍ₀)` and transverse `w ∈ ℍ₀⊥`,
   `|[a, b, w]|² = 4 |a ×₃ b|² |w|²` (vanishing iff `a, b` commute or `w = 0`).
2. For any two distinct unit pure-imaginary quaternionic states `s₁ ≠ s₂ ∈ S² ⊂ Im(ℍ₀)`,
   their preimage fibers `π_{ℍ₀}⁻¹(s₁)` and `π_{ℍ₀}⁻¹(s₂)` on `S⁶ \ S³_⊥` are strictly
   disjoint (enforcing PBR `ψ`-ontic disjointness while allowing distinct transverse
   coordinates `λ₄ ≠ λ₄'` over the same `s₁`). -/
theorem wigner_associator_and_pbr_disjoint_fibers
    (a b w : Oct)
    (ha0 : a.c0 = 0) (ha4 : a.c4 = 0) (ha5 : a.c5 = 0) (ha6 : a.c6 = 0) (ha7 : a.c7 = 0)
    (hb0 : b.c0 = 0) (hb4 : b.c4 = 0) (hb5 : b.c5 = 0) (hb6 : b.c6 = 0) (hb7 : b.c7 = 0)
    (hw0 : w.c0 = 0) (hw1 : w.c1 = 0) (hw2 : w.c2 = 0) (hw3 : w.c3 = 0) :
    Oct.normSq (Oct.assoc a b w) = 4 * Oct.normSq (octCross7 a b) * Oct.normSq w ∧
    (∀ s1 s2 lam : Oct, s1 ≠ s2 → ¬ (quatProj lam = s1 ∧ quatProj lam = s2)) := by
  constructor
  · have htr := (oct_transverse_associator_eq_commutator a b w
      ⟨ha4, ha5, ha6, ha7⟩ ⟨hb4, hb5, hb6, hb7⟩ ⟨hw0, hw1, hw2, hw3⟩).1
    rw [htr, Oct.normSq_mul]
    have hcomm : Oct.normSq (a * b - b * a) = 4 * Oct.normSq (octCross7 a b) := by
      simp [Oct.normSq, octCross7, octIm, ha0, ha4, ha5, ha6, ha7, hb0, hb4, hb5, hb6, hb7]
      ring
    rw [hcomm]
  · intro s1 s2 lam hne ⟨h1, h2⟩
    exact hne (h1.symm.trans h2)

end SGM.Reality
