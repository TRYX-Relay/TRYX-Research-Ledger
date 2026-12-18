import Std

/- TRYX Yang Mills N v1.5 • Lean 4.34.0-rc2 • no external packages.
   Finite weights represent squared amplitudes in common integral units.
   The shared magnetic term is an explicit hypothesis of the form model. -/
namespace YM15

theorem recover (n k : Nat) : n + k - k = n := by omega

theorem matchedLag (n a : Nat) : (2*n)*a = n*(2*a) := by grind

theorem signedBalance (x y : Int) :
    (x+y)^2 + (x-y)^2 = 2*(x^2+y^2) := by grind

theorem gapInterval (l₀ e₀ u₀ l₁ e₁ u₁ : Int)
    (a : l₀ ≤ e₀) (b : e₀ ≤ u₀) (c : l₁ ≤ e₁) (d : e₁ ≤ u₁) :
    l₁-u₀ ≤ e₁-e₀ ∧ e₁-e₀ ≤ u₁-l₀ := by omega

def energy (k : Nat) : List (Nat × Nat) → Nat
  | [] => 0
  | (n,w)::xs => (n+k)*(n+k+2)*w + energy k xs

def mass : List (Nat × Nat) → Nat
  | [] => 0
  | (_,w)::xs => w + mass xs

def moment : List (Nat × Nat) → Nat
  | [] => 0
  | (n,w)::xs => n*w + moment xs

theorem shift (k : Nat) (xs : List (Nat × Nat)) :
    energy k xs = energy 0 xs + k*(k+2)*mass xs + 2*k*moment xs := by
  induction xs with
  | nil => simp [energy, mass, moment]
  | cons p xs ih =>
    rcases p with ⟨n,w⟩
    simp only [energy, mass, moment, ih]
    grind

theorem formShift (d k magnetic : Nat) (xs : List (Nat × Nat)) :
    d*energy k xs + magnetic =
      d*energy 0 xs + magnetic + d*k*(k+2)*mass xs + 2*d*k*moment xs := by
  rw [shift k xs]
  grind

theorem shiftFloor (d k magnetic : Nat) (xs : List (Nat × Nat)) :
    d*energy 0 xs + magnetic + d*k*(k+2)*mass xs ≤ d*energy k xs + magnetic := by
  rw [formShift d k magnetic xs]
  exact Nat.le_add_right _ _

theorem independentFloor (g : Nat) (xs : List Nat)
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

theorem twoSquares (e₀ e₁ : Int) (ground : e₀ ≤ 1) (excited : 8 ≤ e₁) :
    7 ≤ e₁ - e₀ := by omega

-- All energies here are multiplied by a common positive denominator s.
theorem periodicTrial (s e₀ e₁ : Int)
    (ground : 769*e₀ ≤ 3072*s) (excited : 4*s ≤ e₁) :
    4*s ≤ 769*(e₁-e₀) := by omega

theorem trialArithmetic : 4*769 - (1+767)*4 = (4 : Nat) := by decide

theorem zipper {α : Type} (q p r s qi pi ri : α → α)
    (hq : ∀ x, qi (q x) = x) (hp : ∀ x, pi (p x) = x)
    (hr : ∀ x, r (ri x) = x) (x : α) :
    pi (qi ((q ∘ p ∘ s ∘ r) (ri x))) = s x := by
  simp only [Function.comp_apply, hr, hq, hp]

theorem signedEdge (x y : Int) :
    (x-y)^2 = x^2 + y^2 - 2*x*y := by grind

theorem transportBand (a b c d : Nat) (h : a ≤ b) (k : c ≤ d) :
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
