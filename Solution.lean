module
public import Mathlib.Analysis.Complex.Basic
public import Mathlib.Analysis.SpecificLimits.Basic
public import Mathlib.LinearAlgebra.Dimension.Constructions
public import Mathlib.LinearAlgebra.Dimension.StrongRankCondition
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Ring

/- One Tension v1.6 • §2. Original namespace names retained for continuity. -/


/- TRYX Yang Mills N v1.5 • Lean 4.34.0-rc2 • no external packages.
   Finite weights represent squared amplitudes in common integral units.
   The shared magnetic term is an explicit hypothesis of the form model. -/
namespace YM15

public theorem recover (n k : Nat) : n + k - k = n := by omega

public theorem matchedLag (n a : Nat) : (2*n)*a = n*(2*a) := by grind

public theorem signedBalance (x y : Int) :
    (x+y)^2 + (x-y)^2 = 2*(x^2+y^2) := by grind

public theorem gapInterval (l₀ e₀ u₀ l₁ e₁ u₁ : Int)
    (a : l₀ ≤ e₀) (b : e₀ ≤ u₀) (c : l₁ ≤ e₁) (d : e₁ ≤ u₁) :
    l₁-u₀ ≤ e₁-e₀ ∧ e₁-e₀ ≤ u₁-l₀ := by omega

@[expose] public def energy (k : Nat) : List (Nat × Nat) → Nat
  | [] => 0
  | (n,w)::xs => (n+k)*(n+k+2)*w + energy k xs

@[expose] public def mass : List (Nat × Nat) → Nat
  | [] => 0
  | (_,w)::xs => w + mass xs

@[expose] public def moment : List (Nat × Nat) → Nat
  | [] => 0
  | (n,w)::xs => n*w + moment xs

public theorem shift (k : Nat) (xs : List (Nat × Nat)) :
    energy k xs = energy 0 xs + k*(k+2)*mass xs + 2*k*moment xs := by
  induction xs with
  | nil => simp [energy, mass, moment]
  | cons p xs ih =>
    rcases p with ⟨n,w⟩
    simp only [energy, mass, moment, ih]
    grind

public theorem formShift (d k magnetic : Nat) (xs : List (Nat × Nat)) :
    d*energy k xs + magnetic =
      d*energy 0 xs + magnetic + d*k*(k+2)*mass xs + 2*d*k*moment xs := by
  rw [shift k xs]
  grind

public theorem shiftFloor (d k magnetic : Nat) (xs : List (Nat × Nat)) :
    d*energy 0 xs + magnetic + d*k*(k+2)*mass xs ≤ d*energy k xs + magnetic := by
  rw [formShift d k magnetic xs]
  exact Nat.le_add_right _ _

public theorem independentFloor (g : Nat) (xs : List Nat)
    (h : ∀ x ∈ xs, x = 0 ∨ g ≤ x) (alive : ∃ x ∈ xs, 0 < x) :
    g ≤ xs.sum := by
  obtain ⟨x,hx,hpos⟩ := alive
  have bound : g ≤ x := by specialize h x hx; omega
  apply Nat.le_trans bound
  clear h
  induction xs with
  | nil => simp at hx
  | cons y ys ih =>
    simp only [List.mem_cons] at hx
    rw [List.sum_cons]
    rcases hx with eq | tail
    · omega
    · have small := ih tail
      omega

public theorem twoSquares (e₀ e₁ : Int) (ground : e₀ ≤ 1) (excited : 8 ≤ e₁) :
    7 ≤ e₁ - e₀ := by omega

-- All energies here are multiplied by a common positive denominator s.
public theorem periodicTrial (s e₀ e₁ : Int)
    (ground : 769*e₀ ≤ 3072*s) (excited : 4*s ≤ e₁) :
    4*s ≤ 769*(e₁-e₀) := by omega

public theorem trialArithmetic : 4*769 - (1+767)*4 = (4 : Nat) := by decide

public theorem zipper {α : Type} (q p r s qi pi ri : α → α)
    (hq : ∀ x, qi (q x) = x) (hp : ∀ x, pi (p x) = x)
    (hr : ∀ x, r (ri x) = x) (x : α) :
    pi (qi ((q ∘ p ∘ s ∘ r) (ri x))) = s x := by
  simp only [Function.comp_apply, hr, hq, hp]

public theorem signedEdge (x y : Int) :
    (x-y)^2 = x^2 + y^2 - 2*x*y := by grind

public theorem transportBand (a b c d : Nat) (h : a ≤ b) (k : c ≤ d) :
    a+c ≤ b+d := by omega

end YM15
#print axioms YM15.zipper
#print axioms YM15.signedEdge
#print axioms YM15.transportBand
#print axioms YM15.recover
#print axioms YM15.matchedLag
#print axioms YM15.signedBalance
#print axioms YM15.gapInterval
#print axioms YM15.shift
#print axioms YM15.formShift
#print axioms YM15.shiftFloor
#print axioms YM15.independentFloor
#print axioms YM15.twoSquares
#print axioms YM15.periodicTrial
#print axioms YM15.trialArithmetic


/- One Tension • supplementary check of §2, T3.
   Finite signed integer amplitudes. Extend by zero at BOTH ends.
   d and t use common scaled units. No spectral assumptions. -/
namespace OneTension

@[expose] public def edges (left : Int) : List Int → Nat
  | [] => left.natAbs ^ 2
  | x :: xs => (x - left).natAbs ^ 2 + edges x xs

@[expose] public def pad : Nat → List Int → List Int
  | 0, xs => xs
  | k+1, xs => 0 :: pad k xs

@[expose] public def packet (n : Nat) : List Int → List (Nat × Nat)
  | [] => []
  | x :: xs => (n, x.natAbs ^ 2) :: packet (n+1) xs

public theorem seam (xs : List Int) (k : Nat) :
    edges 0 (pad k xs) = edges 0 xs := by
  induction k with
  | zero => rfl
  | succ k ih => simp [pad, edges, ih]

public theorem relocate (xs : List Int) (n k : Nat) :
    YM15.energy 0 (packet (n+k) xs) = YM15.energy k (packet n xs) := by
  induction xs generalizing n with
  | nil => rfl
  | cons x xs ih =>
    simp only [packet, YM15.energy, Nat.add_zero]
    rw [show n+k+1 = n+1+k by omega, ih]

public theorem electric (xs : List Int) (k n : Nat) :
    YM15.energy 0 (packet n (pad k xs)) = YM15.energy 0 (packet (n+k) xs) := by
  induction k generalizing n with
  | zero => rfl
  | succ k ih =>
    simp only [pad, packet, YM15.energy]
    rw [ih, show n+1+k = n+(k+1) by omega]
    simp

@[expose] public def q (d t : Nat) (xs : List Int) :=
  d * YM15.energy 0 (packet 0 xs) + t * edges 0 xs

public theorem actualShift (xs : List Int) (d t k : Nat) :
    q d t (pad k xs) = q d t xs + d*k*(k+2)*YM15.mass (packet 0 xs)
      + 2*d*k*YM15.moment (packet 0 xs) := by
  unfold q
  rw [seam, electric, relocate, YM15.formShift]

public theorem actualFloor (xs : List Int) (d t k : Nat) :
    q d t xs + d*k*(k+2)*YM15.mass (packet 0 xs) ≤ q d t (pad k xs) := by
  rw [actualShift]
  exact Nat.le_add_right _ _

public theorem boundaryControl : edges 0 [1] = 2 ∧ edges 0 [0,1] = 2 ∧
    edges 0 [1,-1] = 6 ∧ edges 0 [1,1] = 2 := by decide

end OneTension
#print axioms OneTension.seam
#print axioms OneTension.relocate
#print axioms OneTension.electric
#print axioms OneTension.actualShift
#print axioms OneTension.actualFloor
#print axioms OneTension.boundaryControl

/- One Tension • §2 • complex half-line Jacobi form.
   Vin = common domain of the three convergent series.
   spectralSpacing takes variational certificates. levelSpacing and firstGap derive bounds directly. -/
noncomputable section
namespace OneTension.Analytic
public abbrev SeqC := ℕ → ℂ
@[expose] public def w (x : SeqC) (n : ℕ) : ℝ := ‖x n‖ ^ 2
@[expose] public def cas (n : ℕ) : ℝ := (n : ℝ) * (n + 2)
@[expose] public def el (x : SeqC) (n : ℕ) := cas n * w x n
@[expose] public def edge (x : SeqC) : ℕ → ℝ
  | 0 => w x 0
  | n+1 => ‖x (n+1) - x n‖ ^ 2
@[expose] public def Vin (x : SeqC) := Summable (w x) ∧ Summable (el x) ∧ Summable (edge x)
@[expose] public def mass (x : SeqC) := ∑' n, w x n
@[expose] public def q (d t : ℝ) (x : SeqC) := d * (∑' n, el x n) + t * (∑' n, edge x n)
@[expose] public def cut (k : ℕ) : SeqC →ₗ[ℂ] SeqC where
  toFun x n := x (n+k)
  map_add' _ _ := rfl
  map_smul' _ _ := rfl
@[expose] public def zeros (x : SeqC) (k : ℕ) := ∀ i : ℕ, i < k → x i = 0

public theorem edgeCut {x : SeqC} {k : ℕ} (z : zeros x k) (n : ℕ) :
    edge (cut k x) n = edge x (n+k) := by
  cases n with
  | zero =>
    cases k with
    | zero => rfl
    | succ k =>
      simp [edge,w,cut,z k (Nat.lt_succ_self k)]
  | succ n =>
    rw [Nat.succ_add]
    simp [edge,cut,Nat.succ_add]

public theorem tailSum {f : ℕ → ℝ} (hf : Summable f) {k : ℕ}
    (hz : ∀ i, i < k → f i = 0) : (∑' n, f (n+k)) = ∑' n, f n := by
  have h := hf.sum_add_tsum_nat_add k
  rw [Finset.sum_eq_zero (fun i hi => hz i (Finset.mem_range.mp hi)), zero_add] at h
  exact h

public theorem cutForm {x : SeqC} {k : ℕ} (hx : Vin x) (z : zeros x k) :
    Vin (cut k x) ∧ mass (cut k x) = mass x ∧
    (∑' n, edge (cut k x) n) = ∑' n, edge x n ∧
    (∑' n, el (cut k x) n) + cas k * mass x ≤ ∑' n, el x n := by
  obtain ⟨hw,he,hg⟩ := hx
  have zw : ∀ i, i < k → w x i = 0 := fun i hi => by simp [w,z i hi]
  have ze : ∀ i, i < k → el x i = 0 := fun i hi => by simp [el,zw i hi]
  have zg : ∀ i, i < k → edge x i = 0 := by
    intro i hi
    cases i with
    | zero => exact zw 0 hi
    | succ j => simp [edge,z _ hi,z j (Nat.lt_of_succ_lt hi)]
  have eq : edge (cut k x) = fun n => edge x (n+k) := funext (edgeCut z)
  have hw' : Summable (w (cut k x)) := (summable_nat_add_iff k).mpr hw
  have he' := (summable_nat_add_iff k).mpr he
  have hineq : ∀ n, el (cut k x) n + cas k * w (cut k x) n ≤ el x (n+k) := by
    intro n
    change cas n * w x (n+k) + cas k * w x (n+k) ≤ cas (n+k) * w x (n+k)
    rw [← add_mul]
    apply mul_le_mul_of_nonneg_right _ (sq_nonneg _)
    unfold cas
    push_cast
    nlinarith [mul_nonneg (Nat.cast_nonneg (α := ℝ) n) (Nat.cast_nonneg (α := ℝ) k)]
  have hu : Summable (el (cut k x)) := Summable.of_nonneg_of_le
    (fun n => by unfold el cas w; positivity)
    (fun n => le_trans (le_add_of_nonneg_right (by unfold cas w; positivity)) (hineq n)) he'
  have hm : mass (cut k x) = mass x := tailSum hw zw
  refine ⟨⟨hw',hu,eq.symm ▸ (summable_nat_add_iff k).mpr hg⟩,hm,?_,?_⟩
  · rw [eq,tailSum hg zg]
  · have h := (hu.add (hw'.mul_left (cas k))).tsum_le_tsum hineq he'
    rw [hu.tsum_add (hw'.mul_left (cas k)),tsum_mul_left,tailSum he ze] at h
    rw [← hm]
    exact h

public theorem formFloor {d : ℝ} (hd : 0 ≤ d) (t : ℝ) {x : SeqC} {k : ℕ}
    (hx : Vin x) (z : zeros x k) :
    q d t (cut k x) + d * cas k * mass x ≤ q d t x := by
  obtain ⟨_,_,hg,he⟩ := cutForm hx z
  unfold q
  rw [hg]
  linarith [mul_le_mul_of_nonneg_left he hd]

public abbrev Coeff (n : ℕ) := Fin n → ℂ
@[expose] public def first (k : ℕ) : SeqC →ₗ[ℂ] Coeff k where
  toFun x i := x i.val
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

/-- A bound on all form-domain vectors annihilated by j linear tests. -/
@[expose] public def Lower (d t : ℝ) (j : ℕ) (a : ℝ) :=
  ∃ L : SeqC →ₗ[ℂ] Coeff j, ∀ x, Vin x → L x = 0 → a * mass x ≤ q d t x

/-- A trial space of dimension j+1 with a common upper bound. -/
@[expose] public def Upper (d t : ℝ) (j : ℕ) (b : ℝ) :=
  ∃ U : Coeff (j+1) →ₗ[ℂ] SeqC, Function.Injective U ∧
    ∀ v, Vin (U v) ∧ q d t (U v) ≤ b * mass (U v)

public theorem positiveMass {x : SeqC} (hx : Vin x) (hne : x ≠ 0) : 0 < mass x := by
  obtain ⟨i,hi⟩ : ∃ i, x i ≠ 0 := by
    by_contra! h
    exact hne (funext h)
  exact hx.1.tsum_pos (fun i => sq_nonneg _) i (pow_pos (norm_pos_iff.mpr hi) 2)

public theorem spectralSpacing {d t a b : ℝ} {j k : ℕ} (hd : 0 ≤ d)
    (lo : Lower d t j a) (up : Upper d t (j+k) b) :
    a + d * cas k ≤ b := by
  obtain ⟨L,hL⟩ := lo
  obtain ⟨U,inj,hU⟩ := up
  let A := ((L.comp (cut k)).prod (first k)).comp U
  have hA : ¬ Function.Injective A := by
    intro h
    have hdim := LinearMap.finrank_le_finrank_of_injective h
    simp only [Module.finrank_prod,Module.finrank_pi,Fintype.card_fin] at hdim
    omega
  obtain ⟨v,hv,hv0⟩ : ∃ v, A v = 0 ∧ v ≠ 0 := by
    by_contra! h
    apply hA
    intro x y heq
    exact sub_eq_zero.mp (h (x-y) (by rw [map_sub,heq,sub_self]))
  have h0 : U v ≠ 0 := fun eq => hv0 (inj (eq.trans (map_zero U).symm))
  have hz : zeros (U v) k := fun i hi => congrFun (congrArg Prod.snd hv) ⟨i,hi⟩
  have hl : L (cut k (U v)) = 0 := congrArg Prod.fst hv
  obtain ⟨hvin,hub⟩ := hU v
  obtain ⟨hcut,hm,_,_⟩ := cutForm hvin hz
  have hlow := hL _ hcut hl
  rw [hm] at hlow
  apply le_of_mul_le_mul_right _ (positiveMass hvin h0)
  rw [add_mul]
  exact le_trans (add_le_add hlow (le_refl _)) ((formFloor hd t hvin hz).trans hub)


@[expose] public def embed (j : ℕ) : Coeff (j+1) →ₗ[ℂ] SeqC where
  toFun v i := if hi : i < j+1 then v ⟨i,hi⟩ else 0
  map_add' := by
    intro x y
    funext i
    by_cases h : i ≤ j <;> simp [h]
  map_smul' := by
    intro c x
    funext i
    by_cases h : i ≤ j <;> simp [h]

public theorem trialExists (d t : ℝ) (j : ℕ) (hd : 0 ≤ d) (ht : 0 ≤ t) :
    Upper d t j ((j+2 : ℝ) * (d * cas (j+2) + 4*t)) := by
  refine ⟨embed j,?_,?_⟩
  · intro x y h
    funext i
    simpa [embed,Nat.le_of_lt_succ i.isLt] using congrFun h i.val
  intro v
  let x := embed j v
  have zero : ∀ n, j+1 ≤ n → x n = 0 := by
    intro n hn
    simp [x,embed,Nat.not_le.mpr (Nat.lt_of_succ_le hn)]
  let S := Finset.range (j+2)
  have zw : ∀ i ∉ S, w x i = 0 := by
    intro i hi
    simp only [S,Finset.mem_range] at hi
    simp [w,zero i (by omega)]
  have ze : ∀ i ∉ S, el x i = 0 := by
    intro i hi
    simp [el,zw i hi]
  have zg : ∀ i ∉ S, edge x i = 0 := by
    intro i hi
    simp only [S,Finset.mem_range] at hi
    cases i with
    | zero => omega
    | succ i => simp [edge,zero (i+1) (by omega),zero i (by omega)]
  have hw : Summable (w x) := summable_of_ne_finset_zero zw
  refine ⟨⟨hw,summable_of_ne_finset_zero ze,summable_of_ne_finset_zero zg⟩,?_⟩
  have bound : ∀ n, w x n ≤ mass x :=
    fun n => hw.le_tsum n (fun i _ => sq_nonneg _)
  have hE : ∀ n ∈ S, el x n ≤ cas (j+2) * mass x := by
    intro n hn
    have hc : cas n ≤ cas (j+2) := by
      have hz : (n : ℝ) ≤ ((j+2 : ℕ) : ℝ) := by
        exact_mod_cast (Finset.mem_range.mp hn).le
      exact mul_le_mul hz (add_le_add hz (le_refl 2)) (by positivity) (by positivity)
    exact mul_le_mul hc (bound n) (sq_nonneg _) (by unfold cas; positivity)
  have hG : ∀ n ∈ S, edge x n ≤ 4 * mass x := by
    intro n _
    cases n with
    | zero => unfold edge; nlinarith [bound 0,show 0 ≤ w x 0 from sq_nonneg _]
    | succ i =>
      have h₁ := bound i
      have h₂ := bound (i+1)
      unfold w at h₁ h₂
      rw [edge]
      have h₃ := pow_le_pow_left₀ (norm_nonneg _) (norm_sub_le (x (i+1)) (x i)) 2
      nlinarith [sq_nonneg (‖x (i+1)‖ - ‖x i‖)]
  change q d t x ≤ _
  unfold q
  rw [tsum_eq_sum ze,tsum_eq_sum zg]
  have he := Finset.sum_le_sum hE
  have hg := Finset.sum_le_sum hG
  simp only [Finset.sum_const,S,Finset.card_range,nsmul_eq_mul,Nat.cast_add,Nat.cast_ofNat] at he hg
  exact (add_le_add (mul_le_mul_of_nonneg_left he hd)
    (mul_le_mul_of_nonneg_left hg ht)).trans (le_of_eq (by ring))


@[expose] public def level (d t : ℝ) (j : ℕ) := sSup {a | Lower d t j a}

public theorem lowerZero {d t : ℝ} (hd : 0 ≤ d) (ht : 0 ≤ t) (j : ℕ) :
    Lower d t j 0 := by
  refine ⟨0,fun x _ _ => ?_⟩
  rw [zero_mul]
  unfold q
  apply add_nonneg
  · exact mul_nonneg hd (tsum_nonneg fun i => by unfold el cas w; positivity)
  · exact mul_nonneg ht (tsum_nonneg fun i => by cases i <;> simp only [edge,w] <;> positivity)

public theorem levelBounded {d t : ℝ} (hd : 0 ≤ d) (ht : 0 ≤ t) (j : ℕ) :
    BddAbove {a | Lower d t j a} := by
  refine ⟨(j+2 : ℝ) * (d * cas (j+2) + 4*t),?_⟩
  intro a ha
  have h := spectralSpacing (j:=j) (k:=0) hd (show Lower d t j a from ha) (trialExists d t j hd ht)
  simpa [cas] using h

public theorem transfer {d t a : ℝ} {j : ℕ} (hd : 0 ≤ d) (k : ℕ)
    (ha : Lower d t j a) : Lower d t (j+k) (a + d * cas k) := by
  obtain ⟨L,hL⟩ := ha
  let B : SeqC →ₗ[ℂ] Coeff (j+k) := {
    toFun := fun x => Fin.addCases (motive := fun _ => ℂ) (L (cut k x)) (first k x)
    map_add' := by
      intro x y
      funext i
      refine Fin.addCases ?_ ?_ i <;> intro n <;> simp
    map_smul' := by
      intro c x
      funext i
      refine Fin.addCases ?_ ?_ i <;> intro n <;> simp }
  refine ⟨B,?_⟩
  intro x hx hb
  have hz : zeros x k := by
    intro i hi
    let u : Fin k := ⟨i,hi⟩
    have hh := congrFun hb (Fin.natAdd j u)
    change Fin.addCases (motive := fun _ => ℂ) (L (cut k x)) (first k x) (Fin.natAdd j u) = 0 at hh
    rw [Fin.addCases_right] at hh
    exact hh
  have hl : L (cut k x) = 0 := by
    funext i
    simpa [B] using congrFun hb (Fin.castAdd k i)
  obtain ⟨hcut,hm,_,_⟩ := cutForm hx hz
  have hlow := hL _ hcut hl
  rw [hm] at hlow
  rw [add_mul]
  exact (add_le_add hlow (le_refl _)).trans (formFloor hd t hx hz)

public theorem levelSpacing {d t : ℝ} (hd : 0 ≤ d) (ht : 0 ≤ t) (j k : ℕ) :
    level d t j + d * cas k ≤ level d t (j+k) := by
  apply (le_sub_iff_add_le).mp
  refine csSup_le ⟨0,lowerZero hd ht j⟩ ?_
  intro a ha
  apply (le_sub_iff_add_le).mpr
  exact le_csSup (levelBounded hd ht (j+k)) (transfer hd k (show Lower d t j a from ha))

public theorem firstGap {d t : ℝ} (hd : 0 < d) (ht : 0 ≤ t) :
    0 < 3*d ∧ 3*d ≤ level d t 1 - level d t 0 := by
  have h := levelSpacing hd.le ht 0 1
  norm_num [cas] at h
  constructor <;> linarith

/-- Matching lower and upper data identify the level, without assuming
    the spacing inequality. This is the interface to an operator proof. -/
public theorem identify {d t a : ℝ} {j : ℕ} (hd : 0 ≤ d) (ht : 0 ≤ t)
    (lo : Lower d t j a) (up : Upper d t j a) : level d t j = a := by
  apply le_antisymm
  · refine csSup_le ⟨0,lowerZero hd ht j⟩ ?_
    intro b hb
    have h := spectralSpacing (j:=j) (k:=0) hd (show Lower d t j b from hb) up
    simpa [cas] using h
  · exact le_csSup (levelBounded hd ht j) lo

/-- The physical coefficients of the single-square model in §1. -/
public theorem oneSquare (g a : ℝ) (hg : 0 < g) (ha : 0 < a) :
    let d := g^2 / (2*a)
    let t := 2 / (a*g^2)
    0 < 3*d ∧ 3*d ≤ level d t 1 - level d t 0 := by
  dsimp only
  exact firstGap (by positivity) (by positivity)

end OneTension.Analytic
#print axioms OneTension.Analytic.identify
#print axioms OneTension.Analytic.oneSquare

#print axioms OneTension.Analytic.edgeCut
#print axioms OneTension.Analytic.tailSum
#print axioms OneTension.Analytic.cutForm
#print axioms OneTension.Analytic.formFloor
#print axioms OneTension.Analytic.positiveMass
#print axioms OneTension.Analytic.spectralSpacing
#print axioms OneTension.Analytic.trialExists
#print axioms OneTension.Analytic.lowerZero
#print axioms OneTension.Analytic.levelBounded
#print axioms OneTension.Analytic.transfer
#print axioms OneTension.Analytic.levelSpacing
#print axioms OneTension.Analytic.firstGap
