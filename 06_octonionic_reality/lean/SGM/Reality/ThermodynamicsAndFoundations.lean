import SGM.Algebra.BimoduleOctonions
import SGM.Particle.Octonionic7D
import SGM.Fields.BandwidthGravity
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic

/-!
# Paper VI — Thermodynamics, Aperture Uncertainty, Bell--CHSH, Gödel--Tarski--Chaitin, and PBR/Wigner Thresholds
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
5. **`godel_tarski_chaitin_completeness_and_censorship`** (`thm:godel_completeness_7d`,
   `eq:futamura_degree_invariance`--`eq:double_portal_censorship`):
   - Abstract Kleene `s-m-n` derivation of Futamura Projections 1--3 and halting-domain invariance
     over arbitrary untyped program-code spaces `Code`;
   - Explicit prefix-free bit-doubling code `prefixDoubleEnc` with proved prefix-freeness, finite
     `Finset` Kraft sum `< 1/2`, arbitrary infinite proof-set `tsum` (`kraftProofWeightInf V ≤ 1/2`,
     `> 0 ↔ ∃ pi, V pi`), AND exact multi-proof geometric tail enclosure
     `(∀ pi, V pi → d ≤ pi.length) → kraftProofWeightInf V ≤ (1/2)^(d+1)`;
   - Exact real `Filter.Tendsto` Tier-3 Cartan indicator limit `lim_{λ→+∞} p₁/(p₁ + e^{-4λ}(1-p₁)) = 1_{p₁>0}`
     and exact 4-way Provable/Refutable/Independent/Inconsistent classification;
   - Chaitin Kraft incompressibility fraction `> 1 - 2^{-c}`, Cantor--Lawvere diagonal
     impossibility `∀ f : α → α → Bool, ¬ Function.Surjective f`, dyadic Planck-aperture ceiling,
     and exact rational cosmic enclosures for Hubble (`L_max ≤ 805`; `d ≤ 401` canonical / `d ≤ 804`
     aggregate) and particle horizon (`L_max ≤ 812`; `d ≤ 405` canonical / `d ≤ 811` aggregate).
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

/-- Explicit four local deterministic CHSH assignments `(A₀, A₁, B₀, B₁) ∈ {-1, +1}⁴`
achieving Hall's sharp bound `S_CHSH = 2 + 6 D` (`thm:7d_realism_uniqueness`, `eq:hall_superdet_bound`):
- `k = 0`: `(-1, +1, +1, -1)` (CHSH terms `(-1, +1, +1, +1)`, bad only on `s = 00`);
- `k = 1`: `(+1, +1, +1, -1)` (CHSH terms `(+1, -1, +1, +1)`, bad only on `s = 01`);
- `k = 2`: `(+1, -1, +1, +1)` (CHSH terms `(+1, +1, -1, +1)`, bad only on `s = 10`);
- `k = 3`: `(+1, +1, +1, +1)` (CHSH terms `(+1, +1, +1, -1)`, bad only on `s = 11`). -/
def hallA0 : Fin 4 → ℝ
  | 0 => -1
  | 1 => 1
  | 2 => 1
  | 3 => 1

def hallA1 : Fin 4 → ℝ
  | 0 => 1
  | 1 => 1
  | 2 => -1
  | 3 => 1

def hallB0 : Fin 4 → ℝ
  | _ => 1

def hallB1 : Fin 4 → ℝ
  | 0 => -1
  | 1 => -1
  | 2 => 1
  | 3 => 1

/-- Symmetric 4-state setting-conditional hidden-variable distributions
`μ_s = (1 - 3 D) μ_unif + 3 D μ_s^PR` on `Fin 4` for `D ∈ [0, 1/3]`. -/
noncomputable def hallDist (D : ℝ) (s k : Fin 4) : ℝ :=
  if k = s then (1 - 3 * D) / 4 else (1 + D) / 4

/-- **General Finite-Space Hall Superdeterminism Upper Bound**
(`thm:7d_realism_uniqueness`, `eq:hall_superdet_bound`):
For ANY finite ontic space `ι`, ANY local deterministic `±1` assignments `A₀, A₁, B₀, B₁ : ι → ℝ`
(`A₀(k)² = A₁(k)² = B₀(k)² = B₁(k)² = 1`), and ANY four setting-conditional probability
distributions `μ₀₀, μ₀₁, μ₁₀, μ₁₁ : ι → ℝ` with pairwise total-variation distances
`(1/2) ∑ |μ_s k - μ₀₀ k| ≤ D`:
`|E₀₀ + E₀₁ + E₁₀ - E₁₁| ≤ 2 + 6 D`. -/
theorem hall_chsh_general_upper_bound
    {ι : Type*} [Fintype ι]
    (A0 A1 B0 B1 μ00 μ01 μ10 μ11 : ι → ℝ)
    (hA0 : ∀ k, A0 k ^ 2 = 1) (hA1 : ∀ k, A1 k ^ 2 = 1)
    (hB0 : ∀ k, B0 k ^ 2 = 1) (hB1 : ∀ k, B1 k ^ 2 = 1)
    (hμ00_nn : ∀ k, 0 ≤ μ00 k) (hμ00_sum : ∑ k : ι, μ00 k = 1)
    {D : ℝ}
    (htv01 : (1 / 2 : ℝ) * ∑ k : ι, |μ01 k - μ00 k| ≤ D)
    (htv10 : (1 / 2 : ℝ) * ∑ k : ι, |μ10 k - μ00 k| ≤ D)
    (htv11 : (1 / 2 : ℝ) * ∑ k : ι, |μ11 k - μ00 k| ≤ D) :
    |(∑ k : ι, μ00 k * (A0 k * B0 k)) +
     (∑ k : ι, μ01 k * (A0 k * B1 k)) +
     (∑ k : ι, μ10 k * (A1 k * B0 k)) -
     (∑ k : ι, μ11 k * (A1 k * B1 k))| ≤ 2 + 6 * D := by
  have hunit : ∀ x : ℝ, x ^ 2 = 1 → |x| = 1 := fun x hx => by
    rcases sq_eq_one_iff.mp hx with rfl | rfl <;> norm_num
  have hdet : ∀ k : ι, |A0 k * B0 k + A0 k * B1 k + A1 k * B0 k - A1 k * B1 k| ≤ 2 := by
    intro k
    rcases sq_eq_one_iff.mp (hA0 k) with h1 | h1 <;>
    rcases sq_eq_one_iff.mp (hA1 k) with h2 | h2 <;>
    rcases sq_eq_one_iff.mp (hB0 k) with h3 | h3 <;>
    rcases sq_eq_one_iff.mp (hB1 k) with h4 | h4 <;>
    simp [h1, h2, h3, h4] <;> norm_num
  have hbase : |∑ k : ι, μ00 k * (A0 k * B0 k + A0 k * B1 k + A1 k * B0 k - A1 k * B1 k)| ≤ 2 := by
    calc |∑ k : ι, μ00 k * (A0 k * B0 k + A0 k * B1 k + A1 k * B0 k - A1 k * B1 k)|
        ≤ ∑ k : ι, |μ00 k * (A0 k * B0 k + A0 k * B1 k + A1 k * B0 k - A1 k * B1 k)| :=
          Finset.abs_sum_le_sum_abs _ _
      _ ≤ ∑ k : ι, μ00 k * 2 := by
          refine Finset.sum_le_sum fun k _ => ?_
          rw [abs_mul, abs_of_nonneg (hμ00_nn k)]
          exact mul_le_mul_of_nonneg_left (hdet k) (hμ00_nn k)
      _ = 2 := by rw [← Finset.sum_mul, hμ00_sum]; ring
  have hdiff_bound : ∀ (f μ : ι → ℝ), (∀ k, |f k| = 1) →
      (1 / 2 : ℝ) * ∑ k : ι, |μ k - μ00 k| ≤ D →
      |∑ k : ι, (μ k - μ00 k) * f k| ≤ 2 * D := by
    intro f μ hf htv
    calc |∑ k : ι, (μ k - μ00 k) * f k|
        ≤ ∑ k : ι, |(μ k - μ00 k) * f k| := Finset.abs_sum_le_sum_abs _ _
      _ = ∑ k : ι, |μ k - μ00 k| := by
          refine Finset.sum_congr rfl fun k _ => by rw [abs_mul, hf k, mul_one]
      _ ≤ 2 * D := by linarith
  have h01 : |∑ k : ι, (μ01 k - μ00 k) * (A0 k * B1 k)| ≤ 2 * D :=
    hdiff_bound (fun k => A0 k * B1 k) μ01
      (fun k => by rw [abs_mul, hunit _ (hA0 k), hunit _ (hB1 k), mul_one]) htv01
  have h10 : |∑ k : ι, (μ10 k - μ00 k) * (A1 k * B0 k)| ≤ 2 * D :=
    hdiff_bound (fun k => A1 k * B0 k) μ10
      (fun k => by rw [abs_mul, hunit _ (hA1 k), hunit _ (hB0 k), mul_one]) htv10
  have h11 : |∑ k : ι, (μ11 k - μ00 k) * (A1 k * B1 k)| ≤ 2 * D :=
    hdiff_bound (fun k => A1 k * B1 k) μ11
      (fun k => by rw [abs_mul, hunit _ (hA1 k), hunit _ (hB1 k), mul_one]) htv11
  have hsplit :
      (∑ k : ι, μ00 k * (A0 k * B0 k)) +
      (∑ k : ι, μ01 k * (A0 k * B1 k)) +
      (∑ k : ι, μ10 k * (A1 k * B0 k)) -
      (∑ k : ι, μ11 k * (A1 k * B1 k)) =
      (∑ k : ι, μ00 k * (A0 k * B0 k + A0 k * B1 k + A1 k * B0 k - A1 k * B1 k)) +
      (∑ k : ι, (μ01 k - μ00 k) * (A0 k * B1 k)) +
      (∑ k : ι, (μ10 k - μ00 k) * (A1 k * B0 k)) -
      (∑ k : ι, (μ11 k - μ00 k) * (A1 k * B1 k)) := by
    simp only [← Finset.sum_add_distrib, ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun k _ => by ring
  rw [hsplit]
  set S0 := ∑ k : ι, μ00 k * (A0 k * B0 k + A0 k * B1 k + A1 k * B0 k - A1 k * B1 k)
  set d1 := ∑ k : ι, (μ01 k - μ00 k) * (A0 k * B1 k)
  set d2 := ∑ k : ι, (μ10 k - μ00 k) * (A1 k * B0 k)
  set d3 := ∑ k : ι, (μ11 k - μ00 k) * (A1 k * B1 k)
  have ht1 := abs_sub (S0 + d1 + d2) d3
  have ht2 := abs_add_le (S0 + d1) d2
  have ht3 := abs_add_le S0 d1
  linarith

/-- **Octonionic Bell Associator Norm, CHSH Saturation at `2√2`, and Sharp Hall Bound**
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
   - Full `Fin 4` sharpness: for every `D ∈ [0, 1/3]`, the four explicit local deterministic
     assignments `hallA0, hallA1, hallB0, hallB1 : Fin 4 → {-1, +1}` and setting-conditional
     distributions `hallDist D s : Fin 4 → ℝ` satisfy `0 ≤ hallDist D s k`,
     `∑ k, hallDist D s k = 1`, exact pairwise TV distance
     `(1/2) ∑ k |hallDist D s₁ k - hallDist D s₂ k| = D` for all `s₁ ≠ s₂`, and
     exact CHSH correlator `E₀₀ + E₀₁ + E₁₀ - E₁₁ = 2 + 6 D`. -/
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
      (∀ s k : Fin 4, 0 ≤ hallDist D s k) ∧
      (∀ s : Fin 4, ∑ k : Fin 4, hallDist D s k = 1) ∧
      (∀ s1 s2 : Fin 4, s1 ≠ s2 →
        (1 / 2 : ℝ) * ∑ k : Fin 4, |hallDist D s1 k - hallDist D s2 k| = D) ∧
      (∑ k : Fin 4, hallDist D 0 k * (hallA0 k * hallB0 k)) +
      (∑ k : Fin 4, hallDist D 1 k * (hallA0 k * hallB1 k)) +
      (∑ k : Fin 4, hallDist D 2 k * (hallA1 k * hallB0 k)) -
      (∑ k : Fin 4, hallDist D 3 k * (hallA1 k * hallB1 k)) = 2 + 6 * D) := by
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
    refine ⟨?_, ?_, ?_, ?_⟩
    · intro s k
      unfold hallDist
      split_ifs <;> linarith
    · intro s
      fin_cases s <;> (simp [Fin.sum_univ_four, hallDist]; ring)
    · intro s1 s2 hne
      have habs_pos : |(1 + D) / 4 - (1 - 3 * D) / 4| = D := by
        have h1 : (1 + D) / 4 - (1 - 3 * D) / 4 = D := by ring
        rw [h1, abs_of_nonneg hD0]
      have habs_neg : |(1 - 3 * D) / 4 - (1 + D) / 4| = D := by
        have h2 : (1 - 3 * D) / 4 - (1 + D) / 4 = -D := by ring
        rw [h2, abs_neg, abs_of_nonneg hD0]
      fin_cases s1 <;> fin_cases s2 <;>
        first
        | exact absurd rfl hne
        | (simp [Fin.sum_univ_four, hallDist, habs_pos, habs_neg]; ring)
    · simp [Fin.sum_univ_four, hallDist, hallA0, hallA1, hallB0, hallB1]
      ring

/-! ### Part 4: Wigner's-Friend Order-3 Associator & PBR Disjoint-Fiber Geometry -/

/-- Normalized `S⁶ \ S³_⊥ -> S²` projection `π_{ℍ₀}(Λ) = λ₃ / |λ₃|` (`eq:quat_projection`). -/
noncomputable def quatProj (lam : Oct) : Oct :=
  let n3 := Real.sqrt (lam.c1 ^ 2 + lam.c2 ^ 2 + lam.c3 ^ 2)
  ⟨0, lam.c1 / n3, lam.c2 / n3, lam.c3 / n3, 0, 0, 0, 0⟩

/-- **Wigner's-Friend Order-3 Associator Threshold & PBR Disjoint-Fiber Zero-Overlap Theorem**
(`thm:rival_models_exclusion`, `thm:einstein_hv_measurement_resolution`,
`eq:wigner_friend_associator`, `eq:pbr_disjoint_fibers`):
1. For pure-imaginary `a, b ∈ Im(ℍ₀)` and transverse `w ∈ ℍ₀⊥`,
   `|[a, b, w]|² = 4 |a ×₃ b|² |w|²` (vanishing iff `a, b` commute or `w = 0`).
2. For any two distinct unit pure-imaginary quaternionic states `s₁ ≠ s₂ ∈ S² ⊂ Im(ℍ₀)`:
   - their preimage fibers `π_{ℍ₀}⁻¹(s₁)` and `π_{ℍ₀}⁻¹(s₂)` are strictly disjoint, AND
   - any two nonnegative ontic densities `ρ₁, ρ₂ : Oct → ℝ` supported inside `π_{ℍ₀}⁻¹(s₁)`
     and `π_{ℍ₀}⁻¹(s₂)` have identically zero pointwise PBR overlap `min (ρ₁ Λ) (ρ₂ Λ) = 0`. -/
theorem wigner_associator_and_pbr_disjoint_fibers
    (a b w : Oct)
    (ha0 : a.c0 = 0) (ha4 : a.c4 = 0) (ha5 : a.c5 = 0) (ha6 : a.c6 = 0) (ha7 : a.c7 = 0)
    (hb0 : b.c0 = 0) (hb4 : b.c4 = 0) (hb5 : b.c5 = 0) (hb6 : b.c6 = 0) (hb7 : b.c7 = 0)
    (hw0 : w.c0 = 0) (hw1 : w.c1 = 0) (hw2 : w.c2 = 0) (hw3 : w.c3 = 0) :
    Oct.normSq (Oct.assoc a b w) = 4 * Oct.normSq (octCross7 a b) * Oct.normSq w ∧
    (∀ s1 s2 lam : Oct, s1 ≠ s2 → ¬ (quatProj lam = s1 ∧ quatProj lam = s2)) ∧
    (∀ (s1 s2 : Oct) (ρ1 ρ2 : Oct → ℝ), s1 ≠ s2 →
      (∀ lam, 0 ≤ ρ1 lam) → (∀ lam, 0 ≤ ρ2 lam) →
      (∀ lam, quatProj lam ≠ s1 → ρ1 lam = 0) →
      (∀ lam, quatProj lam ≠ s2 → ρ2 lam = 0) →
      ∀ lam : Oct, min (ρ1 lam) (ρ2 lam) = 0) := by
  refine ⟨?_, ?_, ?_⟩
  · have htr := (oct_transverse_associator_eq_commutator a b w
      ⟨ha4, ha5, ha6, ha7⟩ ⟨hb4, hb5, hb6, hb7⟩ ⟨hw0, hw1, hw2, hw3⟩).1
    rw [htr, Oct.normSq_mul]
    have hcomm : Oct.normSq (a * b - b * a) = 4 * Oct.normSq (octCross7 a b) := by
      simp [Oct.normSq, octCross7, octIm, ha0, ha4, ha5, ha6, ha7, hb0, hb4, hb5, hb6, hb7]
      ring
    rw [hcomm]
  · intro s1 s2 lam hne ⟨h1, h2⟩
    exact hne (h1.symm.trans h2)
  · intro s1 s2 ρ1 ρ2 hne h1nn h2nn hsupp1 hsupp2 lam
    by_cases hq : quatProj lam = s1
    · have hne2 : quatProj lam ≠ s2 := by rw [hq]; exact hne
      rw [hsupp2 lam hne2, min_eq_right (h1nn lam)]
    · rw [hsupp1 lam hq, min_eq_left (h2nn lam)]

/-! ### Part 5: Four-Part G\"odel--Tarski--Chaitin Completeness & Double Portal Censorship -/

/-- Explicit prefix-free bit-doubling code `enc : List Bool → List Bool` doubling each bit and
terminating with `[false, true]` (`thm:godel_completeness_7d`(ii)). -/
def prefixDoubleEnc : List Bool → List Bool
  | [] => [false, true]
  | b :: rest => b :: b :: prefixDoubleEnc rest

/-- Length of the prefix-free bit-doubling code: `|enc(π)| = 2 |π| + 2`. -/
lemma prefixDoubleEnc_length (xs : List Bool) :
    (prefixDoubleEnc xs).length = 2 * xs.length + 2 := by
  induction xs with
  | nil => rfl
  | cons b rest ih =>
    simp only [prefixDoubleEnc, List.length_cons, ih]
    omega

/-- Prefix-freeness of `prefixDoubleEnc`: no codeword is a proper prefix of another. -/
lemma prefixDoubleEnc_prefix_free :
    ∀ xs ys : List Bool, prefixDoubleEnc xs <+: prefixDoubleEnc ys → xs = ys := by
  intro xs
  induction xs with
  | nil =>
    intro ys hpre
    cases ys with
    | nil => rfl
    | cons b rest =>
      simp only [prefixDoubleEnc] at hpre
      rcases hpre with ⟨t, ht⟩
      cases b <;> simp at ht
  | cons a rest ih =>
    intro ys hpre
    cases ys with
    | nil =>
      simp only [prefixDoubleEnc] at hpre
      rcases hpre with ⟨t, ht⟩
      cases a <;> simp at ht
    | cons b rest' =>
      simp only [prefixDoubleEnc] at hpre
      rcases hpre with ⟨t, ht⟩
      simp only [List.cons_append, List.cons.injEq] at ht
      rcases ht with ⟨hab, _, htail⟩
      subst hab
      congr 1
      exact ih rest' ⟨t, htail⟩

/-- Individual prefix-free bit-doubling Kraft weight `2^{-(2|π| + 2)}` of a derivation string `π`. -/
noncomputable def kraftTerm (pi : List Bool) : ℝ :=
  ((1 : ℝ) / 2) ^ (prefixDoubleEnc pi).length

/-- Prefix-free Kraft proof weight `p₁(S) = ∑_{π ∈ S} 2^{-(2|π| + 2)}` on any finite set of
derivation strings `S : Finset (List Bool)`. -/
noncomputable def kraftProofWeight (S : Finset (List Bool)) : ℝ :=
  ∑ pi ∈ S, kraftTerm pi

/-- Infinite-series prefix-free Kraft proof weight `p₁(V) = ∑'_{π : V π} 2^{-(2|π| + 2)}` over ANY
(finite or countably infinite) proof predicate `V : List Bool → Prop`. -/
noncomputable def kraftProofWeightInf (V : List Bool → Prop) : ℝ :=
  ∑' pi : List Bool, Set.indicator {pi | V pi} kraftTerm pi

/-- Four-way syntactic status of a sentence `φ` relative to a formal theory `T`
(`thm:godel_completeness_7d`(ii), `eq:tier3_four_way_decider`). -/
inductive FourWayStatus where
  | provable
  | refutable
  | independent
  | inconsistent
  deriving DecidableEq

/-- Maps the Tier-3 indicator bit-pair `(B(T, φ), B(T, ¬φ))` to the exact 4-way syntactic verdict. -/
def classifyFourWay : Bool → Bool → FourWayStatus
  | true, false => .provable
  | false, true => .refutable
  | false, false => .independent
  | true, true => .inconsistent

/-- **Four-Part G\"odel--Tarski--Chaitin Completeness, Futamura Invariance, & Portal Censorship**
(`thm:godel_completeness_7d`, `eq:futamura_degree_invariance`--`eq:double_portal_censorship`):
1. **Abstract Kleene `s-m-n` Futamura 1--2--3 projections & halting-domain invariance**: for ANY
   untyped program-code space `Code` equipped with pairing `pair`, operational semantics `eval`,
   code-transformer execution `run`, and a partial-evaluator code `mixCode` obeying the Kleene
   `s-m-n` axioms `eval (run mixCode (pair p s)) d = eval p (pair s d)` and
   `run (run mixCode (pair p s)) d = run p (pair s d)`, the 1st/2nd/3rd Futamura projections
   (`targetT`, `compiler`, `compGen`) satisfy exact operational equivalence and preserve the
   dovetailing halting domain `{C | eval targetT C} = {C | eval decide (pair T C)}`.
2. **Prefix-free Kraft proof weight (both finite `Finset` AND arbitrary infinite `tsum`)**:
   `prefixDoubleEnc` is prefix-free of length `2 |π| + 2`; for every finite `S`,
   `0 ≤ kraftProofWeight S < 1 / 2`; and for EVERY arbitrary (possibly infinite) proof predicate
   `V : List Bool → Prop`, `Set.indicator {pi | V pi} kraftTerm` is `Summable`,
   `0 ≤ kraftProofWeightInf V ≤ 1 / 2` (hence `< 1`), and
   `0 < kraftProofWeightInf V ↔ ∃ pi, V pi`.
3. **Exact Tier-3 Cartan indicator limit & 4-way total decision**: for EVERY `p₁ ∈ [0, 1)`,
   `lim_{λ → +∞} p₁ / (p₁ + e^{-4λ}(1 - p₁)) = 1_{p₁ > 0}` (proved via `Filter.Tendsto`),
   and `classifyFourWay` bijectively separates Provable / Refutable / Independent / Inconsistent.
4. **Chaitin counting, Cantor--Lawvere diagonalization, & exact rational cosmic ceilings**:
   - For all `c ≤ n`, strictly more than `1 - 2^{-c}` of `n`-bit strings escape programs of
     length `< n - c`;
   - For ANY type `α` and `f : α → (α → Bool)`, `¬ Function.Surjective f`;
   - General dyadic aperture equivalence `2^{L+4} < (2^k)^2 ↔ L ≤ 2 k - 5`;
   - Exact rational Hubble-sphere (`R_H / ℓ_P = 1.3725e26 / 1.616255e-35`) enclosure
     `2^809 < (R_H/ℓ_P)^4 < 2^810` certifying `L_max ≤ 805` (`d ≤ 401` canonical single-witness,
     `d ≤ 804` unconditional multi-proof aggregate);
   - Exact rational particle-horizon (`R_obs / ℓ_P = 4.4e26 / 1.616255e-35`) enclosure
     `2^816 < (R_obs/ℓ_P)^4 < 2^817` certifying `L_max ≤ 812` (`d ≤ 405` canonical single-witness,
     `d ≤ 811` unconditional multi-proof aggregate). -/
theorem godel_tarski_chaitin_completeness_and_censorship :
    -- (1) Abstract Kleene s-m-n Futamura 1--2--3 projections & halting-domain invariance
    (∀ {Code Output : Type*} (eval : Code → Code → Output) (run : Code → Code → Code)
        (pair : Code → Code → Code) (mixCode decide T : Code)
        (_hsmn_eval : ∀ p s d, eval (run mixCode (pair p s)) d = eval p (pair s d))
        (_hsmn_run : ∀ p s d, run (run mixCode (pair p s)) d = run p (pair s d)),
      let targetT := run mixCode (pair decide T)
      let compiler := run mixCode (pair mixCode decide)
      let compGen := run mixCode (pair mixCode mixCode)
      (∀ C, eval targetT C = eval decide (pair T C)) ∧
      (run compiler T = targetT ∧ ∀ C, eval (run compiler T) C = eval decide (pair T C)) ∧
      (run compGen decide = compiler ∧ run (run compGen decide) T = targetT)) ∧
    (∀ {Code : Type*} (halts : Code → Code → Prop) (run : Code → Code → Code)
        (pair : Code → Code → Code) (mixCode decide T : Code)
        (_hsmn_halts : ∀ p s d, halts (run mixCode (pair p s)) d ↔ halts p (pair s d)),
      {C | halts (run mixCode (pair decide T)) C} = {C | halts decide (pair T C)}) ∧
    -- (2) Prefix-free Kraft proof weight bounds (finite Finset + arbitrary infinite tsum + multi-proof tail)
    (∀ xs ys : List Bool, prefixDoubleEnc xs <+: prefixDoubleEnc ys → xs = ys) ∧
    (∀ S : Finset (List Bool),
      0 ≤ kraftProofWeight S ∧ kraftProofWeight S < 1 / 2 ∧
      (0 < kraftProofWeight S ↔ S.Nonempty)) ∧
    (∀ V : List Bool → Prop,
      Summable (Set.indicator {pi | V pi} kraftTerm) ∧
      0 ≤ kraftProofWeightInf V ∧ kraftProofWeightInf V ≤ 1 / 2 ∧
      (0 < kraftProofWeightInf V ↔ ∃ pi, V pi) ∧
      (∀ d : ℕ, (∀ pi, V pi → d ≤ pi.length) →
        kraftProofWeightInf V ≤ ((1 : ℝ) / 2) ^ (d + 1))) ∧
    -- (3) Exact Tier-3 singular Cartan indicator limit & 4-way classification
    (∀ p1 : ℝ, 0 ≤ p1 → p1 < 1 →
      Filter.Tendsto (fun lam : ℝ => p1 / (p1 + Real.exp (-4 * lam) * (1 - p1)))
        Filter.atTop (nhds (if 0 < p1 then (1 : ℝ) else 0))) ∧
    (∀ pPos pNeg : Bool,
      (classifyFourWay pPos pNeg = .provable ↔ pPos = true ∧ pNeg = false) ∧
      (classifyFourWay pPos pNeg = .refutable ↔ pPos = false ∧ pNeg = true) ∧
      (classifyFourWay pPos pNeg = .independent ↔ pPos = false ∧ pNeg = false) ∧
      (classifyFourWay pPos pNeg = .inconsistent ↔ pPos = true ∧ pNeg = true)) ∧
    -- (4a) Chaitin Kraft incompressibility fraction > 1 - 2^{-c}
    (∀ n c : ℕ, c ≤ n →
      1 - ((1 : ℝ) / 2) ^ c < (((2 ^ n - (2 ^ (n - c) - 1) : ℕ) : ℝ) / (2 ^ n : ℝ))) ∧
    -- (4b) Cantor--Lawvere diagonal no-surjection theorem (no self-complete truth predicate)
    (∀ {α : Type*} (f : α → α → Bool), ¬ Function.Surjective f) ∧
    -- (4c) Dyadic ceiling + exact rational Hubble (805; 401/804) & particle-horizon (812; 405/811) caps
    (∀ k L : ℕ, 3 ≤ k → (2 ^ (L + 4) < (2 ^ k) ^ 2 ↔ L ≤ 2 * k - 5)) ∧
    (let rH : ℚ := (13725 * 10 ^ 63 : ℚ) / 1616255
     (2 : ℚ) ^ 809 < rH ^ 4 ∧ rH ^ 4 < (2 : ℚ) ^ 810 ∧
     (∀ L : ℕ, (2 : ℚ) ^ (L + 4) < rH ^ 4 ↔ L ≤ 805) ∧
     (∀ d : ℕ, 2 * d + 2 ≤ 805 ↔ d ≤ 401) ∧
     (∀ d : ℕ, d + 1 ≤ 805 ↔ d ≤ 804)) ∧
    (let rObs : ℚ := (44 * 10 ^ 66 : ℚ) / 1616255
     (2 : ℚ) ^ 816 < rObs ^ 4 ∧ rObs ^ 4 < (2 : ℚ) ^ 817 ∧
     (∀ L : ℕ, (2 : ℚ) ^ (L + 4) < rObs ^ 4 ↔ L ≤ 812) ∧
     (∀ d : ℕ, 2 * d + 2 ≤ 812 ↔ d ≤ 405) ∧
     (∀ d : ℕ, d + 1 ≤ 812 ↔ d ≤ 811)) := by
  have hterm_pos : ∀ pi : List Bool, 0 < kraftTerm pi := fun pi => by
    unfold kraftTerm; positivity
  have hfin_bound : ∀ S : Finset (List Bool),
      0 ≤ kraftProofWeight S ∧ kraftProofWeight S < 1 / 2 ∧
      (0 < kraftProofWeight S ↔ S.Nonempty) := by
    intro S
    have hnn : 0 ≤ kraftProofWeight S :=
      Finset.sum_nonneg fun pi _ => (hterm_pos pi).le
    have hpos_iff : 0 < kraftProofWeight S ↔ S.Nonempty := by
      constructor
      · intro hpos
        by_contra hempty
        rw [Finset.not_nonempty_iff_eq_empty] at hempty
        rw [hempty] at hpos
        simp [kraftProofWeight] at hpos
      · rintro ⟨pi0, hpi0⟩
        have hle : kraftTerm pi0 ≤ kraftProofWeight S :=
          Finset.single_le_sum (fun pi _ => (hterm_pos pi).le) hpi0
        exact lt_of_lt_of_le (hterm_pos pi0) hle
    have hlt_half : kraftProofWeight S < 1 / 2 := by
      set N := S.sup List.length
      have hmaps : ∀ pi ∈ S, pi.length ∈ Finset.range (N + 1) := fun pi hpi => by
        rw [Finset.mem_range]
        exact Nat.lt_succ_of_le (Finset.le_sup (f := List.length) hpi)
      have hdecomp : kraftProofWeight S =
          ∑ k ∈ Finset.range (N + 1),
            ∑ pi ∈ S.filter (fun pi => pi.length = k), kraftTerm pi := by
        unfold kraftProofWeight
        exact (Finset.sum_fiberwise_of_maps_to hmaps _).symm
      rw [hdecomp]
      have hfiber_le : ∀ k : ℕ,
          ∑ pi ∈ S.filter (fun pi => pi.length = k), kraftTerm pi ≤
            (1 / 4 : ℝ) * ((1 : ℝ) / 2) ^ k := by
        intro k
        have hconst : ∑ pi ∈ S.filter (fun pi => pi.length = k), kraftTerm pi =
            ((S.filter (fun pi => pi.length = k)).card : ℝ) * ((1 : ℝ) / 2) ^ (2 * k + 2) := by
          calc ∑ pi ∈ S.filter (fun pi => pi.length = k), kraftTerm pi
              = ∑ _pi ∈ S.filter (fun pi => pi.length = k), ((1 : ℝ) / 2) ^ (2 * k + 2) := by
                  refine Finset.sum_congr rfl fun pi hpi => ?_
                  unfold kraftTerm
                  rw [prefixDoubleEnc_length, (Finset.mem_filter.mp hpi).2]
            _ = ((S.filter (fun pi => pi.length = k)).card : ℝ) * ((1 : ℝ) / 2) ^ (2 * k + 2) := by
                  rw [Finset.sum_const, nsmul_eq_mul]
        rw [hconst]
        have hcard_le : (S.filter (fun pi => pi.length = k)).card ≤ 2 ^ k := by
          let f : List Bool → (Fin k → Bool) := fun pi i => pi.getD i.val false
          have hinj : Set.InjOn f (S.filter (fun pi => pi.length = k) : Set (List Bool)) := by
            intro a ha b hb hab
            have hal : a.length = k := (Finset.mem_filter.mp (Finset.mem_coe.mp ha)).2
            have hbl : b.length = k := (Finset.mem_filter.mp (Finset.mem_coe.mp hb)).2
            apply List.ext_get (hal.trans hbl.symm)
            intro i hi1 hi2
            have hfi := congr_fun hab ⟨i, hal ▸ hi1⟩
            simp only [f, List.getD_eq_getElem?_getD, List.getElem?_eq_getElem hi1,
                       List.getElem?_eq_getElem hi2, Option.getD_some] at hfi
            exact hfi
          have hsub := Finset.card_le_card_of_injOn f (fun _ _ => Finset.mem_univ _) hinj
          simpa [Fintype.card_pi, Fintype.card_bool] using hsub
        have hcard_real : ((S.filter (fun pi => pi.length = k)).card : ℝ) ≤ (2 : ℝ) ^ k := by
          exact_mod_cast hcard_le
        have hpow_nn : (0 : ℝ) ≤ ((1 : ℝ) / 2) ^ (2 * k + 2) := by positivity
        calc ((S.filter (fun pi => pi.length = k)).card : ℝ) * ((1 : ℝ) / 2) ^ (2 * k + 2)
            ≤ (2 : ℝ) ^ k * ((1 : ℝ) / 2) ^ (2 * k + 2) :=
              mul_le_mul_of_nonneg_right hcard_real hpow_nn
          _ = (1 / 4 : ℝ) * ((1 : ℝ) / 2) ^ k := by
              rw [pow_add, pow_mul]
              have hhalf : ((1 : ℝ) / 2) ^ 2 = (1 / 4 : ℝ) := by norm_num
              have hmul : (2 : ℝ) ^ k * (((1 : ℝ) / 2) ^ 2) ^ k = ((1 : ℝ) / 2) ^ k := by
                rw [← mul_pow]
                have h2 : (2 : ℝ) * ((1 : ℝ) / 2) ^ 2 = (1 : ℝ) / 2 := by norm_num
                rw [h2]
              calc (2 : ℝ) ^ k * ((((1 : ℝ) / 2) ^ 2) ^ k * ((1 : ℝ) / 2) ^ 2)
                  = ((2 : ℝ) ^ k * (((1 : ℝ) / 2) ^ 2) ^ k) * ((1 : ℝ) / 2) ^ 2 := by ring
                _ = ((1 : ℝ) / 2) ^ k * (1 / 4 : ℝ) := by rw [hmul, hhalf]
                _ = (1 / 4 : ℝ) * ((1 : ℝ) / 2) ^ k := by ring
      have hsum_le : ∑ k ∈ Finset.range (N + 1),
          ∑ pi ∈ S.filter (fun pi => pi.length = k), kraftTerm pi ≤
          ∑ k ∈ Finset.range (N + 1), (1 / 4 : ℝ) * ((1 : ℝ) / 2) ^ k :=
        Finset.sum_le_sum fun k _ => hfiber_le k
      have hgeom : ∀ m : ℕ, ∑ k ∈ Finset.range (m + 1), (1 / 4 : ℝ) * ((1 : ℝ) / 2) ^ k =
          1 / 2 - (1 / 4 : ℝ) * ((1 : ℝ) / 2) ^ m := by
        intro m
        induction m with
        | zero => norm_num
        | succ m ih =>
          rw [Finset.sum_range_succ, ih]
          ring
      have hstrict : ∑ k ∈ Finset.range (N + 1), (1 / 4 : ℝ) * ((1 : ℝ) / 2) ^ k < 1 / 2 := by
        rw [hgeom N]
        have hpos : (0 : ℝ) < (1 / 4 : ℝ) * ((1 : ℝ) / 2) ^ N := by positivity
        linarith
      exact lt_of_le_of_lt hsum_le hstrict
    exact ⟨hnn, hlt_half, hpos_iff⟩
  refine ⟨?_, ?_, prefixDoubleEnc_prefix_free, hfin_bound, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · -- (1a) Abstract Kleene s-m-n derivation of Futamura Projections 1, 2, 3
    intro Code Output eval run pair mixCode decide T hsmn_eval hsmn_run
    refine ⟨fun C => hsmn_eval decide T C, ?_, ?_⟩
    · have hcomp : run (run mixCode (pair mixCode decide)) T = run mixCode (pair decide T) :=
        hsmn_run mixCode decide T
      exact ⟨hcomp, fun C => by rw [hcomp]; exact hsmn_eval decide T C⟩
    · have hgen : run (run mixCode (pair mixCode mixCode)) decide =
          run mixCode (pair mixCode decide) :=
        hsmn_run mixCode mixCode decide
      exact ⟨hgen, by rw [hgen]; exact hsmn_run mixCode decide T⟩
  · -- (1b) Halting-domain invariance under s-m-n partial evaluation
    intro Code halts run pair mixCode decide T hsmn_halts
    ext C
    exact hsmn_halts decide T C
  · -- (2b) Arbitrary infinite proof-set tsum Kraft bound ≤ 1/2
    intro V
    have hsum_all : Summable kraftTerm :=
      summable_of_sum_le (fun pi => (hterm_pos pi).le) (fun S => (hfin_bound S).2.1.le)
    have htsum_all_le : ∑' pi : List Bool, kraftTerm pi ≤ 1 / 2 :=
      Real.tsum_le_of_sum_le (fun pi => (hterm_pos pi).le) (fun S => (hfin_bound S).2.1.le)
    have hV_nn : ∀ pi : List Bool, 0 ≤ Set.indicator {pi | V pi} kraftTerm pi := fun pi =>
      Set.indicator_nonneg (fun _ _ => (hterm_pos _).le) pi
    have hV_le : ∀ pi : List Bool, Set.indicator {pi | V pi} kraftTerm pi ≤ kraftTerm pi := fun pi =>
      Set.indicator_le_self' (fun _ _ => (hterm_pos _).le) pi
    have hsum_V : Summable (Set.indicator {pi | V pi} kraftTerm) :=
      Summable.of_nonneg_of_le hV_nn hV_le hsum_all
    have hnn_V : 0 ≤ kraftProofWeightInf V := tsum_nonneg hV_nn
    have hle_half : kraftProofWeightInf V ≤ 1 / 2 :=
      le_trans (hsum_V.tsum_le_tsum hV_le hsum_all) htsum_all_le
    have hpos_iff : 0 < kraftProofWeightInf V ↔ ∃ pi, V pi := by
      constructor
      · intro hpos
        by_contra hno
        have hzero : ∀ pi, Set.indicator {pi | V pi} kraftTerm pi = 0 := fun pi => by
          apply Set.indicator_of_notMem
          intro hmem
          exact hno ⟨pi, hmem⟩
        have heq : kraftProofWeightInf V = 0 := by
          unfold kraftProofWeightInf
          simp [hzero]
        linarith
      · rintro ⟨pi0, hpi0⟩
        have hsingle : kraftTerm pi0 ≤ kraftProofWeightInf V := by
          have h1 := hsum_V.le_tsum pi0 (fun b _ => hV_nn b)
          simpa [kraftProofWeightInf, Set.indicator_of_mem (show pi0 ∈ {pi | V pi} from hpi0)] using h1
        exact lt_of_lt_of_le (hterm_pos pi0) hsingle
    have htail_bound : ∀ d : ℕ, (∀ pi, V pi → d ≤ pi.length) →
        kraftProofWeightInf V ≤ ((1 : ℝ) / 2) ^ (d + 1) := by
      intro d hmind
      refine Real.tsum_le_of_sum_le hV_nn fun S => ?_
      -- Every finite subset of {pi ∈ S | V pi} has all lengths in [d, N]
      have hS_eq : ∑ pi ∈ S, Set.indicator {pi | V pi} kraftTerm pi ≤
          ∑ pi ∈ S.filter (fun pi => d ≤ pi.length), kraftTerm pi := by
        have h1 : ∑ pi ∈ S, Set.indicator {pi | V pi} kraftTerm pi ≤
            ∑ pi ∈ S, Set.indicator {pi | d ≤ pi.length} kraftTerm pi := by
          refine Finset.sum_le_sum fun pi _ => ?_
          by_cases hV : V pi
          · have hge : d ≤ pi.length := hmind pi hV
            simp [Set.indicator_of_mem (show pi ∈ {pi | V pi} from hV),
                  Set.indicator_of_mem (show pi ∈ {pi | d ≤ pi.length} from hge)]
          · rw [Set.indicator_of_notMem (show pi ∉ {pi | V pi} from hV)]
            exact Set.indicator_nonneg (fun _ _ => (hterm_pos _).le) pi
        have h2 : ∑ pi ∈ S, Set.indicator {pi | d ≤ pi.length} kraftTerm pi =
            ∑ pi ∈ S.filter (fun pi => d ≤ pi.length), kraftTerm pi := by
          rw [Finset.sum_filter]
          refine Finset.sum_congr rfl fun pi _ => ?_
          by_cases hge : d ≤ pi.length
          · simp [hge]
          · simp [hge]
        linarith
      set S' := S.filter (fun pi => d ≤ pi.length)
      set M := max d (S'.sup List.length)
      have hmaps : ∀ pi ∈ S', pi.length ∈ Finset.Ico d (M + 1) := fun pi hpi => by
        rw [Finset.mem_Ico]
        exact ⟨(Finset.mem_filter.mp hpi).2,
               Nat.lt_succ_of_le (le_trans (Finset.le_sup (f := List.length) hpi) (le_max_right _ _))⟩
      have hdecomp : ∑ pi ∈ S', kraftTerm pi =
          ∑ k ∈ Finset.Ico d (M + 1),
            ∑ pi ∈ S'.filter (fun pi => pi.length = k), kraftTerm pi :=
        (Finset.sum_fiberwise_of_maps_to hmaps _).symm
      have hfiber_le : ∀ k : ℕ,
          ∑ pi ∈ S'.filter (fun pi => pi.length = k), kraftTerm pi ≤
            (1 / 4 : ℝ) * ((1 : ℝ) / 2) ^ k := by
        intro k
        have hconst : ∑ pi ∈ S'.filter (fun pi => pi.length = k), kraftTerm pi =
            ((S'.filter (fun pi => pi.length = k)).card : ℝ) * ((1 : ℝ) / 2) ^ (2 * k + 2) := by
          calc ∑ pi ∈ S'.filter (fun pi => pi.length = k), kraftTerm pi
              = ∑ _pi ∈ S'.filter (fun pi => pi.length = k), ((1 : ℝ) / 2) ^ (2 * k + 2) := by
                  refine Finset.sum_congr rfl fun pi hpi => ?_
                  unfold kraftTerm
                  rw [prefixDoubleEnc_length, (Finset.mem_filter.mp hpi).2]
            _ = ((S'.filter (fun pi => pi.length = k)).card : ℝ) * ((1 : ℝ) / 2) ^ (2 * k + 2) := by
                  rw [Finset.sum_const, nsmul_eq_mul]
        rw [hconst]
        have hcard_le : (S'.filter (fun pi => pi.length = k)).card ≤ 2 ^ k := by
          let f : List Bool → (Fin k → Bool) := fun pi i => pi.getD i.val false
          have hinj : Set.InjOn f (S'.filter (fun pi => pi.length = k) : Set (List Bool)) := by
            intro a ha b hb hab
            have hal : a.length = k := (Finset.mem_filter.mp (Finset.mem_coe.mp ha)).2
            have hbl : b.length = k := (Finset.mem_filter.mp (Finset.mem_coe.mp hb)).2
            apply List.ext_get (hal.trans hbl.symm)
            intro i hi1 hi2
            have hfi := congr_fun hab ⟨i, hal ▸ hi1⟩
            simp only [f, List.getD_eq_getElem?_getD, List.getElem?_eq_getElem hi1,
                       List.getElem?_eq_getElem hi2, Option.getD_some] at hfi
            exact hfi
          have hsub := Finset.card_le_card_of_injOn f (fun _ _ => Finset.mem_univ _) hinj
          simpa [Fintype.card_pi, Fintype.card_bool] using hsub
        have hcard_real : ((S'.filter (fun pi => pi.length = k)).card : ℝ) ≤ (2 : ℝ) ^ k := by
          exact_mod_cast hcard_le
        have hpow_nn : (0 : ℝ) ≤ ((1 : ℝ) / 2) ^ (2 * k + 2) := by positivity
        calc ((S'.filter (fun pi => pi.length = k)).card : ℝ) * ((1 : ℝ) / 2) ^ (2 * k + 2)
            ≤ (2 : ℝ) ^ k * ((1 : ℝ) / 2) ^ (2 * k + 2) :=
              mul_le_mul_of_nonneg_right hcard_real hpow_nn
          _ = (1 / 4 : ℝ) * ((1 : ℝ) / 2) ^ k := by
              rw [pow_add, pow_mul]
              have hhalf : ((1 : ℝ) / 2) ^ 2 = (1 / 4 : ℝ) := by norm_num
              have hmul : (2 : ℝ) ^ k * (((1 : ℝ) / 2) ^ 2) ^ k = ((1 : ℝ) / 2) ^ k := by
                rw [← mul_pow]
                have h2 : (2 : ℝ) * ((1 : ℝ) / 2) ^ 2 = (1 : ℝ) / 2 := by norm_num
                rw [h2]
              calc (2 : ℝ) ^ k * ((((1 : ℝ) / 2) ^ 2) ^ k * ((1 : ℝ) / 2) ^ 2)
                  = ((2 : ℝ) ^ k * (((1 : ℝ) / 2) ^ 2) ^ k) * ((1 : ℝ) / 2) ^ 2 := by ring
                _ = ((1 : ℝ) / 2) ^ k * (1 / 4 : ℝ) := by rw [hmul, hhalf]
                _ = (1 / 4 : ℝ) * ((1 : ℝ) / 2) ^ k := by ring
      have hsum_tail : ∑ k ∈ Finset.Ico d (M + 1), (1 / 4 : ℝ) * ((1 : ℝ) / 2) ^ k ≤
          ((1 : ℝ) / 2) ^ (d + 1) := by
        have hgeom_tail : ∀ t : ℕ,
            ∑ k ∈ Finset.Ico d (d + t + 1), (1 / 4 : ℝ) * ((1 : ℝ) / 2) ^ k =
              ((1 : ℝ) / 2) ^ (d + 1) - (1 / 4 : ℝ) * ((1 : ℝ) / 2) ^ (d + t) := by
          intro t
          induction t with
          | zero =>
            simp only [add_zero, Nat.Ico_succ_singleton, Finset.sum_singleton]
            rw [pow_succ]
            ring
          | succ t ih =>
            have hle : d ≤ d + t + 1 := by omega
            rw [show d + (t + 1) + 1 = (d + t + 1) + 1 by omega,
                Finset.sum_Ico_succ_top hle, ih]
            rw [show d + (t + 1) = (d + t) + 1 by omega, pow_succ]
            ring
        have hdM : d ≤ M := le_max_left _ _
        have hrew : M + 1 = d + (M - d) + 1 := by omega
        rw [hrew, hgeom_tail (M - d)]
        have hpos : (0 : ℝ) ≤ (1 / 4 : ℝ) * ((1 : ℝ) / 2) ^ (d + (M - d)) := by positivity
        linarith
      calc ∑ pi ∈ S, Set.indicator {pi | V pi} kraftTerm pi
          ≤ ∑ pi ∈ S', kraftTerm pi := hS_eq
        _ = ∑ k ∈ Finset.Ico d (M + 1),
              ∑ pi ∈ S'.filter (fun pi => pi.length = k), kraftTerm pi := hdecomp
        _ ≤ ∑ k ∈ Finset.Ico d (M + 1), (1 / 4 : ℝ) * ((1 : ℝ) / 2) ^ k :=
            Finset.sum_le_sum fun k _ => hfiber_le k
        _ ≤ ((1 : ℝ) / 2) ^ (d + 1) := hsum_tail
    exact ⟨hsum_V, hnn_V, hle_half, hpos_iff, htail_bound⟩
  · intro p1 hp0 _hp1
    by_cases hp : 0 < p1
    · simp only [hp, ↓reduceIte]
      have hneg4 : Filter.Tendsto (fun lam : ℝ => -4 * lam) Filter.atTop Filter.atBot :=
        Filter.Tendsto.const_mul_atTop_of_neg (by norm_num : (-4 : ℝ) < 0) Filter.tendsto_id
      have hexp : Filter.Tendsto (fun lam : ℝ => Real.exp (-4 * lam)) Filter.atTop (nhds 0) :=
        Real.tendsto_exp_atBot.comp hneg4
      have hden : Filter.Tendsto (fun lam : ℝ => p1 + Real.exp (-4 * lam) * (1 - p1))
          Filter.atTop (nhds (p1 + 0 * (1 - p1))) :=
        tendsto_const_nhds.add (hexp.mul tendsto_const_nhds)
      have hdiv : Filter.Tendsto (fun lam : ℝ => p1 / (p1 + Real.exp (-4 * lam) * (1 - p1)))
          Filter.atTop (nhds (p1 / (p1 + 0 * (1 - p1)))) :=
        (tendsto_const_nhds (x := p1)).div hden (by linarith : p1 + 0 * (1 - p1) ≠ 0)
      simpa [div_self hp.ne'] using hdiv
    · have hp_eq : p1 = 0 := le_antisymm (not_lt.mp hp) hp0
      have hite : (if 0 < p1 then (1 : ℝ) else 0) = 0 := by simp [hp]
      rw [hite]
      simp only [hp_eq, zero_div]
      exact tendsto_const_nhds
  · intro pPos pNeg
    cases pPos <;> cases pNeg <;> simp [classifyFourWay]
  · intro n c hcn
    have h2n_pos : (0 : ℝ) < (2 : ℝ) ^ n := by positivity
    have h2nc_pos : 1 ≤ 2 ^ (n - c) := Nat.one_le_two_pow
    have hle : 2 ^ (n - c) - 1 ≤ 2 ^ n :=
      le_trans (Nat.sub_le _ _) (Nat.pow_le_pow_right (by norm_num) (Nat.sub_le n c))
    have hcast : ((2 ^ n - (2 ^ (n - c) - 1) : ℕ) : ℝ) =
        (2 : ℝ) ^ n - (2 : ℝ) ^ (n - c) + 1 := by
      have hsub1 : ((2 ^ n - (2 ^ (n - c) - 1) : ℕ) : ℝ) =
          ((2 ^ n : ℕ) : ℝ) - ((2 ^ (n - c) - 1 : ℕ) : ℝ) := Nat.cast_sub hle
      have hsub2 : ((2 ^ (n - c) - 1 : ℕ) : ℝ) = ((2 ^ (n - c) : ℕ) : ℝ) - 1 :=
        Nat.cast_sub h2nc_pos
      rw [hsub1, hsub2]
      push_cast
      ring
    rw [hcast]
    have hsplit : ((2 : ℝ) ^ n - (2 : ℝ) ^ (n - c) + 1) / (2 : ℝ) ^ n =
        1 - ((1 : ℝ) / 2) ^ c + 1 / (2 : ℝ) ^ n := by
      have hpow : (2 : ℝ) ^ (n - c) * (2 : ℝ) ^ c = (2 : ℝ) ^ n := by
        rw [← pow_add, Nat.sub_add_cancel hcn]
      have hdivc : (2 : ℝ) ^ (n - c) / (2 : ℝ) ^ n = ((1 : ℝ) / 2) ^ c := by
        rw [one_div, inv_pow, div_eq_iff h2n_pos.ne', ← hpow]
        field_simp [(show (2 : ℝ) ^ c ≠ 0 by positivity)]
      calc ((2 : ℝ) ^ n - (2 : ℝ) ^ (n - c) + 1) / (2 : ℝ) ^ n
          = (2 : ℝ) ^ n / (2 : ℝ) ^ n - (2 : ℝ) ^ (n - c) / (2 : ℝ) ^ n + 1 / (2 : ℝ) ^ n := by ring
        _ = 1 - ((1 : ℝ) / 2) ^ c + 1 / (2 : ℝ) ^ n := by rw [div_self h2n_pos.ne', hdivc]
    rw [hsplit]
    have hpos : (0 : ℝ) < 1 / (2 : ℝ) ^ n := by positivity
    linarith
  · intro α f hsurj
    rcases hsurj (fun x => !(f x x)) with ⟨d, hd⟩
    have hdd := congr_fun hd d
    cases h : f d d <;> simp [h] at hdd
  · intro k L hk
    have hsq : (2 ^ k) ^ 2 = 2 ^ (2 * k) := by rw [← pow_mul]; ring_nf
    rw [hsq, Nat.pow_lt_pow_iff_right (by norm_num : 1 < 2)]
    omega
  · dsimp only
    have hlo : (2 : ℚ) ^ 809 < ((13725 * 10 ^ 63 : ℚ) / 1616255) ^ 4 := by
      have h2 : (2 : ℚ) ^ 809 = (((2 : ℚ) ^ 101) ^ 2) ^ 4 * 2 := by
        rw [← pow_mul, ← pow_mul, ← pow_succ]
      rw [h2]
      norm_num
    have hhi : ((13725 * 10 ^ 63 : ℚ) / 1616255) ^ 4 < (2 : ℚ) ^ 810 := by
      have h2 : (2 : ℚ) ^ 810 = (((2 : ℚ) ^ 101) ^ 2) ^ 4 * (2 : ℚ) ^ 2 := by
        rw [← pow_mul, ← pow_mul, ← pow_add]
      rw [h2]
      norm_num
    refine ⟨hlo, hhi, ?_, fun d => by omega, fun d => by omega⟩
    intro L
    constructor
    · intro hlt
      by_contra hnot
      have hge : 810 ≤ L + 4 := by omega
      have hpow : (2 : ℚ) ^ 810 ≤ (2 : ℚ) ^ (L + 4) :=
        pow_le_pow_right₀ (by norm_num : (1 : ℚ) ≤ 2) hge
      exact not_lt_of_ge hpow (lt_trans hlt hhi)
    · intro hle
      have hpow : (2 : ℚ) ^ (L + 4) ≤ (2 : ℚ) ^ 809 :=
        pow_le_pow_right₀ (by norm_num : (1 : ℚ) ≤ 2) (by omega)
      exact lt_of_le_of_lt hpow hlo
  · dsimp only
    have hlo : (2 : ℚ) ^ 816 < ((44 * 10 ^ 66 : ℚ) / 1616255) ^ 4 := by
      have h2 : (2 : ℚ) ^ 816 = (((2 : ℚ) ^ 102) ^ 2) ^ 4 := by
        rw [← pow_mul, ← pow_mul]
      rw [h2]
      norm_num
    have hhi : ((44 * 10 ^ 66 : ℚ) / 1616255) ^ 4 < (2 : ℚ) ^ 817 := by
      have h2 : (2 : ℚ) ^ 817 = (((2 : ℚ) ^ 102) ^ 2) ^ 4 * 2 := by
        rw [← pow_mul, ← pow_mul, ← pow_succ]
      rw [h2]
      norm_num
    refine ⟨hlo, hhi, ?_, fun d => by omega, fun d => by omega⟩
    intro L
    constructor
    · intro hlt
      by_contra hnot
      have hge : 817 ≤ L + 4 := by omega
      have hpow : (2 : ℚ) ^ 817 ≤ (2 : ℚ) ^ (L + 4) :=
        pow_le_pow_right₀ (by norm_num : (1 : ℚ) ≤ 2) hge
      exact not_lt_of_ge hpow (lt_trans hlt hhi)
    · intro hle
      have hpow : (2 : ℚ) ^ (L + 4) ≤ (2 : ℚ) ^ 816 :=
        pow_le_pow_right₀ (by norm_num : (1 : ℚ) ≤ 2) (by omega)
      exact lt_of_le_of_lt hpow hlo

end SGM.Reality
