# One Tension

**Virgil Lee Gattenby** · TRYX · Yang–Mills Mathic v1.9

[Replay](One_Tension_Mathic_v1_9.py) · [Lean source](One_Tension_v1_9.lean) · [Verification](One_Tension_Receipt_v1_9.json)

**Reader edition for Preprint v2 · 18 December 2026**

**Companion to [Extended Duration Fields](../Extended_Duration_Fields_Preprint_v2.pdf).** The paper cites [v1.8](../One_Tension_v1_8/One_Tension_Mathic_v1_8.md). This edition presents the nine calculations and 34 Lean declarations of the [verified v1.9 specification](One_Tension_Mathic_v1_9.md). Use that original file for computational verification.

On one open SU(2) square, the first excitation costs at least **1.5** at unit coupling and spacing. How close is that guarantee? The first gap lies between **3.26909918549 and 3.26909918555**. The bound comes from shifting the sequence. The interval comes from counting levels.

## From the paper to the proof

The page links open the statements. The last column distinguishes a proof from a numerical example. A receipt field identifies the related calculation. It need not prove the entire statement.

| Paper result | Stage and receipt field | Relation | What supports the claim |
|---|---|---|---|
| [Proposition 1 · p. 10](../Extended_Duration_Fields_Preprint_v2.pdf#page=10) | T2 · `ordered_folds` | X = L⁻¹BR⁻¹ | §1. Ordered cancellation requires a common frame. The fold count tests recovery. Lean checks zipper cancellation. |
| [Lemma 1 · p. 12](../Extended_Duration_Fields_Preprint_v2.pdf#page=12) | T3 · `spectral` | Shift cost = dk(k+2) times norm squared plus the first-moment term | §2. The magnetic differences move together. Lean checks the shift identities and the form bound. |
| [Theorem 1 · p. 12](../Extended_Duration_Fields_Preprint_v2.pdf#page=12) | T3 · `spectral` | E(j+k) − E(j) ≥ dk(k+2) | §2.1. Lean proves levelSpacing and oneSquare for variational levels. The paper identifies the Hamiltonian spectrum. |
| [Corollary 1 · p. 14](../Extended_Duration_Fields_Preprint_v2.pdf#page=14) | T3 · `spectral` | C(T) − C(2T) > 0 | §3. The centered loop has nonzero excited weight. The interval alone cannot certify this overlap. |
| [Proposition 2 · p. 14](../Extended_Duration_Fields_Preprint_v2.pdf#page=14) | T3 · `spectral` | Count below x between two finite inertias | §4. The driver checks both counts at four endpoints per coupling. Lean checks interval subtraction only. |
| [Proposition 3 · p. 16](../Extended_Duration_Fields_Preprint_v2.pdf#page=16) | T4 · `spacetime` | Scalar threshold = least species mass | §5.1. The sector proof supplies the lower bound. The packet check illustrates a scalar model. |
| [Corollary 2 · p. 16](../Extended_Duration_Fields_Preprint_v2.pdf#page=16) | T4 · `spacetime` | C(1) − C(2) ≥ 3/16 | §5.3. The tent support gives the bound. Quadrature estimates the drop. |
| [Proposition 4 · p. 17](../Extended_Duration_Fields_Preprint_v2.pdf#page=17) | T4 · `spacetime` | A fixed positive eigenvalue cannot map to a threshold without an eigenvector | §5.4. The written spectral obstruction concerns unchanged time evolution. No executable identification is claimed. |
| [Proposition 5 · p. 19](../Extended_Duration_Fields_Preprint_v2.pdf#page=19) | T5 · `lyrics` | exp(T times band width) ≤ e | §5.5 and the T5 band estimates. Numerical brackets test the inequality on sample bands. |
| [Proposition 6 · p. 20](../Extended_Duration_Fields_Preprint_v2.pdf#page=20) | T6 · `short_distance` | Sum of site energies = H | §5.5. Half-link and quarter-face weights give the identity. The incidence check tests the mixed signs. |
| [Theorem 2 · p. 23](../Extended_Duration_Fields_Preprint_v2.pdf#page=23) | T7 · `finite_coverage` | Graph gap bounded below by weighted variance comparison | §5.6. The proof needs compactness and a positive ground state. The center scan tests group cases. T8 tests finite variance examples. |
| [Proposition 7 · p. 24](../Extended_Duration_Fields_Preprint_v2.pdf#page=24) | T8 · `pizza` | Quotient gap ≥ cover gap for the pulled-back potential | §5.6. Independent changes of lift restrict the trial space. The descent check exercises finite examples. |
| [Proposition 8 · p. 25](../Extended_Duration_Fields_Preprint_v2.pdf#page=25) | T9 · `adversarial` | Two-square gap ≥ 7/2 at b = 1/4 | §5.7 A2. The cycle argument goes beyond the scan. Lean checks the implication from the supplied energy bounds. |
| [Proposition 9 · p. 26](../Extended_Duration_Fields_Preprint_v2.pdf#page=26) | T9 · `adversarial` | Periodic gap ≥ 4/769 | §5.7 A3. Lean checks rational trial arithmetic. Python checks that optimization improves the bound at this fixed volume. |

## Experiments and YM6b

Open [YM6b](../YM6b_2_15_Preprint_v2.html) locally. In Paper, select a stage, change its input and follow the page link. At T3 compare the two inner endpoints before trying the other couplings. In D1–D7, inspect the change that defeats each proposed shortcut.

In Forecast lab, choose an experiment, fix the seed and save the forecast before running trials. Keep the JSON record. Change one condition at a time. Use the [operator guide](../YM6b_2_15_README.md) for measured inputs and controls.

| Experiment | First comparison | Adverse control |
|---|---|---|
| [A · Light](../Extended_Duration_Fields_Preprint_v2.pdf#page=39) | Predict the three withheld windows from the alternating windows. | Block a slit or shuffle the repeats. |
| [B · Sound](../Extended_Duration_Fields_Preprint_v2.pdf#page=41) | Compare the [stereo stimulus](../One_Tension_Six_Phases.wav) with aligned recordings. | Change a phase and repeat at fixed gain. |
| [C · Mirror](../Extended_Duration_Fields_Preprint_v2.pdf#page=43) | Fit delay against displacement in both directions. | Hold the mirror fixed to measure drift. |

The [decision rule](../Extended_Duration_Fields_Preprint_v2.pdf#page=38) applies to A and B. The mirror has a separate timing rule. A simulated pass describes the chosen model. None of these trials supplies a continuum field or a Lean proof.

## 0 · Review target and execution grammar

This score governs the execution order, formula addresses and proof scope for v1.9. The parent is v1.8. Sections 1–5.6 retain its mathematical construction. Section 5.7 records the three later adversarial controls. Section 6 preserves the campaign judgments. The executable checks finite examples, and the Lean file proves the declarations named at each stage.

**Full replay** requires Python 3.9+, a C++17 compiler named `c++` and Lean 4.34.0-rc2 with [Mathlib at the verified revision](https://github.com/leanprover-community/mathlib4/tree/85e3a25e006c35636f0e53b0e9296caca2685bc0) built and available to Lean. Run from the Mathlib project environment, using the command below. With LEAN_PATH already configured you can omit the first two words. Keep the Markdown, Python and Lean files together. The JSON receipt is an output.

```sh
lake env python3 -B One_Tension_Mathic_v1_9.py --verify
```

Use `--lyrics` for the performance order. Running without flags replays all computational stages and records `lean_rerun=false`. The bundled receipt was generated with `--verify`. A mismatch in cue order, formula, attribution or theorem coverage stops that audit. The compiler reports the dependencies of each declaration.

### TRYX / ENIAD

$V_0\equiv\text{“tryx”}$, followed by $V_n\to P_n\to A_n\to V_{n+1}$ for $n=0,\ldots,8$ in this replay.

The Vault starts with the ordered addresses and expected outputs from the verified v1.8 receipt. Each recursive call checks all prior records and the next address, executes that stage independently, then compares its entire returned value with the retained baseline. The baseline is excluded from the numerical inputs. The full return reconstructs V9 from the nine output keys. Reversed order, duplicate identity, missing data and an omitted last stage must each be rejected. T2–T9 and the T1 identities, calibration targets and control responses retain exact comparison. Only the two measured and two rotated T1 readings admit an absolute difference of $10^{-14}$ from the parent. The receipt preserves the raw readings and the maximum difference. The original calibration tolerance remains $10^{-12}$. Read the **vault** record and each **execution** row’s **return** field to trace the cycle.

At the opening Vault check, identify the version and input. Read T1–T3 as parent Value, T4–T6 as parent Perception and T7–T9 as parent Action. Each triplet uses V, P, A in order. At return, retain the stage, input address, measurement, proof scope and output key. The next pass can recover the same witness through that key. This is the order of review. Independent models keep separate inputs and units.

The score uses **N** for native applications, **M** for methods inherited from the four papered Mathics, **I** for academic imports and **D** for derivations. I01–I07 and D01–D06-L retain the December 17 inventory wording and source links. Each lyric explains the adjacent formula. Only the named replay and Lean declarations supply machine checks. Symbols are local to their formulas.

The inherited `lyrics.ids` block preserves the 23 original inventory IDs. The new `score_cues` sequence contains all 29 cues in execution order, including the boundary and spacing cues N09 and N10. The receipt's `execution` rows identify the corresponding output and the exact Lean names under `YM15`, `OneTension` and `OneTension.Analytic`.

### Formal scope

| Score location | Formal result | Analytic work retained in the text |
|---|---|---|
| §§1–2 | Inverse composition, finite signed equality, complex boundary invariance and variational spacing | Haar reduction, self-adjoint operator construction and identification of operator eigenvalues |
| §§3–4 | Integer interval subtraction and the lower bound for independent sums | Spectral interpretation and certified endpoint construction |
| §5 | Equal lag after subdivision, scalar signed balance and addition of bounds | Scalar field, spectral calculus, continuum integrals and the transport obstruction |
| §§5.5–5.6 | Computational examples only | Ward identities, asymptotics, ground-state comparison and quotient arguments |
| §5.7 | Three conditional inequalities and an exact numerator calculation | Gauge-state selection, Haar moments, variational inputs and the optimized bound |

The original weighted identity carries a common magnetic term. The signed and analytic extensions prove preservation of that term from the differences themselves. Integer interval and energy comparisons use common denominators. No Lean declaration assumes a continuum mass gap.

| Stage | Action | Cue IDs | Receipt |
|---|---|---|---|
| T1 · V | Freeze preparation | N01, N11 | finite_coupling |
| T2 · P | Recover the loop | N02, M02 | ordered_folds |
| T3 · A | Shift the signed form | M01, M03, N09, N03, N10, M04, N12 | spectral |
| T4 · V | Hold the physical lag | N04, N05, I04, I05 | spacetime |
| T5 · P | Calibrate the witnesses | I01, I02, D01, D02, D04-L, D05-L, D06-L | lyrics |
| T6 · A | Compare short distances | I03, D03, I06, I07 | short_distance |
| T7 · V | Address the group | N07 | finite_coverage |
| T8 · P | Test descent | N06 | pizza |
| T9 · A | Challenge the floor | N08 | adversarial |

## What this version establishes

**Restored in §5.6** — all-group finite-graph coverage, a ground-state gap comparison, central quotient inheritance and the two-square test.

**Restored in §5.5** — the Q1.c Ward identity, paired-distance calculations, local product expansion and stress-trace comparison.

**Restored in §5** — the ledger’s four-dimensional quantum comparison field, its joint correlations, positive-time witness, collective bound and same-field test. The original one-plaquette proof is preserved below.

For one open SU(2) plaquette with its magnetic interaction present, the loop observable, vacuum, excitation witness and spectral bound can all be defined using **one Hamiltonian**. For coupling g > 0 and spacing a > 0 the ordered eigenvalues, including multiplicity and starting at index zero, satisfy

$$E_{j+k}-E_j \ge \frac{g^2}{2a}k(k+2) \quad(j,k\ge0).$$

In particular the gap is at least $3g^2/(2a)$. The conclusion covers every representation level of this one spatial cell. The finite computational cutoff is removed by an inequality. Spatial refinement and infinite-volume limits of the coupled four-dimensional theory are **outside this theorem**. No originality or independent peer review is claimed.

### The mathematical change from the earlier controls

The papered V5 record says the H11 executor was constructed from its target. Here the executable starts with the Hamiltonian in the archived *Independent one-plaquette control*. Its inputs are g, a, the SU(2) character rule and the boundary condition. Previously reported gaps are excluded from the calculator. The table below compares outputs only after calculation.

The prior four Mathics supplied techniques. Five archived replay commands from 16 December were rerun in isolated scratch copies and matched their saved standard output. These replays do not settle their respective research problems.

| Reference | Technique used here |
|---|---|
| P=NP | Evaluate the same quadratic form by two independent formulas. Mutate a coefficient and require detection. |
| Collatz | Retain addressed inputs and inverse recovery. A shift of k levels carries its offset, and a missing receiver cannot be silently replaced. |
| Navier–Stokes | Keep signed neighbor terms, positive cost and exact remainder separate. Test deletion of the remainder. |
| Riemann | Use a one-dimensional address, exact interval endpoints and independent checks of the spectral count. |

## T1 · Freeze preparation

**V** · Matched occupied and empty preparations · Receipt `finite_coupling`

Python replay only.

### Lyric N01 · Vault · recursive return

V₀ ≡ “tryx”    Vₙ →ᴾ Pₙ →ᴬ Aₙ → Vₙ₊₁    (n ≥ 0)

> Name the take before the downbeat. Hear it, play it, bring the whole take home. The last return gives the next bar its start.

*TRYX.RH.101626.1808 · Vault check*

### Lyric N11 · Preparation · ordered polar pair

r = u² + v²,  h = √(−2 log(r)/r),  pair = (uh, vh)

> Take the first draw first. Keep its partner for the next coordinate.

[Marsaglia and Bray (1964), A Convenient Method for Generating Normal Variables](https://doi.org/10.1137/1006063)

Seed mt19937_64 with 10105 for the field and 50931 for the frame. Convert each word to binary64, scale by $2^{-64}$ and clamp a rounded 1 to its predecessor. Map two successive draws to $[-1,1)$ and repeat until $0<r≤1$. Disable floating-point contraction. The executable checks the first six field normals against the original stream before scoring. Platform math libraries may round differently.

## 1 · Vault and field construction

Freeze a single square with four oriented SU(2) links, normalized Haar measure and gauge transformations at all four vertices. Fixing a tree leaves the ordered loop U up to conjugation. Product Haar pushes to Haar, since for any fixed first three links the remaining link is Haar after translation or inversion. Thus the physical Hilbert space is the class functions of U. Write its eigenvalues as $e^{\pm i\theta}$. The class measure is $(2/\pi)\sin^2\theta\,d\theta$ on $[0,\pi]$, from spherical coordinates on the unit quaternions.

Use the basis $e_n(\theta)=\sin((n+1)\theta)/\sin\theta$ for $n=0,1,\ldots$. Multiplication by $\sin\theta$ reduces completeness and orthogonality to the sine basis. The normalized real Wilson loop is $W=\cos\theta$. By the sine addition rule

$$We_n=(e_{n-1}+e_{n+1})/2,\qquad e_{-1}=0.$$

Use the ledger's Casimir convention $j(j+1)$ for $j=n/2$. Each of the four links contributes the same Casimir. With $d=g^2/(2a)$ and $t=2/(ag^2)$ the Hamiltonian is

$$(Hu)_n=[d n(n+2)+2t]u_n-t u_{n-1}-t u_{n+1},\qquad u_{-1}=0.$$

The potential is $2t(1-W)$, nonnegative and bounded by $4t$. The diagonal operator has compact resolvent because its entries tend to infinity. Bounded self-adjoint perturbation preserves self-adjointness on the diagonal domain and compactness of the resolvent by the resolvent identity. Its form domain is the sequences with finite $\sum(1+n^2)|u_n|^2$. Finite sequences are a form core.

**Fourth Witness and return.** For the separately tested based-loop identity, let P,Q,R,S be the four child loops transported to one vertex in the recorded order. The outer loop B satisfies $QPSR=B$, so $S=P^{-1}Q^{-1}BR^{-1}$. The executable checks cancellation of oriented edge words at every parent of a 128 by 128 square. Distinct edge IDs are retained. A swapped word must differ as a free word. Particular group evaluations may coincide. This check does not supply a spatial renormalization theorem.

## T2 · Recover the loop

**P** · Address inversion and ordered composition · Receipt `ordered_folds`

Lean · `YM15.recover`, `YM15.zipper`

### Lyric N02 · Fourth Witness · Euler’s Zipper

QPSR = B    ⇒    S = P⁻¹Q⁻¹BR⁻¹

> Bring four loops to one chair. Unwind the first two in reverse, lift the last from the right, and hear the missing voice.

*§1 · based loops in the recorded order*

### Lyric M02 · Collatz · addressed return

Sᵏeₙ = eₙ₊ₖ    (S*)ᵏSᵏ = I    Sᵏ(S*)ᵏ = I − P[0,k)

> Mark the seat you left. Walk back the same number. On the reverse trip, count the empty chairs at the front.

*§2 · P[0,k) projects onto the first k basis vectors*

## 2 · Recursive One Tension inequality

The signed form has two equal readings,

$$q(u)=\sum_{n\ge0}(d n(n+2)+2t)|u_n|^2-2t\operatorname{Re}\sum_{n\ge0}\bar u_n u_{n+1}
= d\sum_{n\ge0}n(n+2)|u_n|^2+t\sum_{n\ge-1}|u_{n+1}-u_n|^2.$$

Define the forward address shift $S^ke_n=e_{n+k}$. It preserves the norm and the magnetic difference sum including the left boundary. It is an isometry onto the subspace with the first k coordinates zero. The left shift recovers the source on that range. One must retain the omitted coordinates to decode arbitrary states.

**Exact accounting.** Subtracting the two forms after the shift gives

$$q(S^ku)-q(u)=d k(k+2)\|u\|^2+2dk\sum_{n\ge0} n|u_n|^2.$$

Both neighbor terms shift together. No assumption of weak mixing, no positivity of individual amplitudes and no fitted lower bound is used. The second term is the retained remainder.

**Proof of the spectral bound.** Let $F$ be the span of the first $j+k+1$ eigenvectors of H. The range of $S^k$ has codimension k, so its intersection with F has dimension at least $j+1$. Pull that intersection back by the left shift. Every vector in the resulting space has Rayleigh quotient at most $E_{j+k}-d k(k+2)$ by exact accounting. The variational principle gives $E_j\le E_{j+k}-d k(k+2)$. This proves the stated result for all j and k. In particular the ground state is simple.

**One Tension interpretation.** In the energy eigenbasis $\psi_j$, put $N_{\rm spec}\psi_j=j\psi_j$. Then $K=H-E_0\ge 3d N_{\rm spec}$ as forms because $j(j+2)\ge3j$. Thus $K\ge3d(I-|\psi_0\rangle\langle\psi_0|)$. This is a lower bound in physical model units. The spectral rank j and the character address n play different roles. Labelling the j-th state by the odd number $2j+1$ gives the arithmetic of a normalized One Tension counter. It does not identify a pre-existing electron trajectory, a dyad Hamiltonian or a universal physical value of κ. The lower bound came from H before any such labeling.

### 2.1 · What the analytic file proves

Let $x$ be a complex sequence with finite mass $\sum_n|x_n|^2$, finite electric sum $\sum_n n(n+2)|x_n|^2$ and finite magnetic sum $M(x)=|x_0|^2+\sum_{n\ge0}|x_{n+1}-x_n|^2$. For clarity, write $L(j)$ for the variational level, $E_j$ for an operator eigenvalue and $L_i$ in M04 for an interval endpoint.

For $d,t\ge0$, $L(j)$ is the supremum of the numbers $b$ for which some $j$ complex linear tests on sequences enforce $q(x)\ge b\|x\|^2$ whenever all tests vanish on a sequence in the form domain. The tests are algebraic. Continuity is not assumed. Zero is admissible. A finite trial space on the first $j+1$ coordinates supplies a finite upper bound by dimension counting.

**Return through the boundary.** If the first $k$ entries vanish, removing them preserves the mass and the magnetic sum. For $k>0$, the edge between $x_{k-1}=0$ and $x_k$ becomes the new boundary term. The electric sum drops by at least $k(k+2)\|x\|^2$. The analytic code proves the inequality by comparing convergent series. The finite signed code also calculates the exact remainder.

**Transfer.** Adjoin $k$ coordinate tests to the $j$ tests applied after cutting. A bound $b$ then gives a bound $b+d k(k+2)$ on the new common kernel. Taking suprema yields

$$L(j+k)\ge L(j)+d k(k+2),\qquad L(1)-L(0)\ge 3g^2/(2a)>0.$$

The second inequality uses $g,a>0$ and the single-square coefficients in §1. Neither conclusion needs a cutoff on sequence length. The theorem **identify** equates $L(j)$ to a proposed energy when a matching lower certificate and a trial space of dimension $j+1$ are supplied. The construction of the self-adjoint operator and those certificates for its eigenvalues remains in the analytic text. The one-square theorem does not assert a continuum gap.

## T3 · Shift the signed form

**Unit case.** Keep 18 coordinates and bound the omitted tail. The four endpoint counts are 0, 1, 1 and 2. The lower gap uses the nearest endpoints and the upper gap uses the farthest.

$$
\begin{aligned}
5.60233546760-2.33323628211 &= 3.26909918549,\\
5.60233546763-2.33323628208 &= 3.26909918555.
\end{aligned}
$$

For an independent check, run `python3 -B Check_Endpoints.py` from this directory. It eliminates the coordinates in reverse order.

**A** · Signed finite shifts, complex sequences and one-square variational levels · Receipt `spectral`

Lean · `YM15.signedEdge`, `YM15.shift`, `YM15.formShift`, `YM15.shiftFloor`, `YM15.gapInterval`

### T3 · Declaration map

| Proof step | Lean declarations |
|---|---|
| Finite zero boundaries | `OneTension.seam`, `OneTension.relocate`, `OneTension.electric` |
| Signed equality and controls | `OneTension.actualShift`, `OneTension.actualFloor`, `OneTension.boundaryControl` |
| Complex boundary and summability | `OneTension.Analytic.edgeCut`, `OneTension.Analytic.tailSum`, `OneTension.Analytic.cutForm` |
| Cost and positive mass | `OneTension.Analytic.formFloor`, `OneTension.Analytic.positiveMass` |
| Variational comparison and trial space | `OneTension.Analytic.spectralSpacing`, `OneTension.Analytic.trialExists` |
| Nonempty, bounded level sets | `OneTension.Analytic.lowerZero`, `OneTension.Analytic.levelBounded` |
| Lift tests and take suprema | `OneTension.Analytic.transfer`, `OneTension.Analytic.levelSpacing` |
| First gap and physical coefficients | `OneTension.Analytic.firstGap`, `OneTension.Analytic.oneSquare` |
| Conditional energy identification | `OneTension.Analytic.identify` |

### Lyric M01 · P=NP · independent readings

q₁(u) = ⟨u,Hu⟩ = q₂(u)    q₂(u) = d Σ n(n+2)|uₙ|² + t Σ |uₙ₊₁−uₙ|²

> One player reads the matrix. One counts steps between the notes. Change a coefficient where it sounds and listen for the split.

*§§1–2 and 4 · difference sum starts at −1 with u₋₁ = 0*

### Lyric M03 · Navier–Stokes · signed remainder

q(Sᵏu) − q(u) − d k(k+2)‖u‖² = 2dk Σ n|uₙ|²

> Let both neighbors move together. Their difference holds its pitch. After the fixed cost, keep every overtone on the bill.

*§2 · exact shift identity for the one-cell form*

### Lyric N09 · One Tension · recover the boundary

x₀ = … = xₖ₋₁ = 0    ⇒    M(cutₖ x) = M(x),    M(x) = |x₀|² + Σₙ≥₀ |xₙ₊₁ − xₙ|²

> Lift the silent bars. Keep the first attack against silence. That first interval belongs to the music.

*§2.1 · edgeCut and cutForm · k = 0 removes nothing*

### Lyric N03 · One Tension · one square

d = g²/(2a)    Eⱼ₊ₖ − Eⱼ ≥ d k(k+2)    (j,k ≥ 0)

> Move the whole chord up one seat. The neighbors keep their spacing. Three d is the least that first step costs.

*§2 · SU(2) single plaquette*

### Lyric N10 · One Tension · variational spacing

L(j+k) ≥ L(j) + d k(k+2)    ⇒    L(1) − L(0) ≥ 3g²/(2a)

> Keep the first j tests. Add k silent seats at the front. Every voice that remains pays at least the same step.

*§2.1 · levelSpacing and oneSquare · positive g and a*

### Lyric M04 · Riemann · interval reading

Eᵢ ∈ [Lᵢ,Uᵢ]    ⇒    L₁−U₀ ≤ E₁−E₀ ≤ U₁−L₀

> For the narrowest gap, lean the two notes inward. For the widest, lean them out. Keep both edges on the page.

*§4 · enclosure arithmetic for certified eigenvalue intervals*

### Lyric N12 · Interval · certified floor

p ≤ E₀ ≤ q < r ≤ E₁ ≤ s  ⇒  r − q ≤ E₁ − E₀ ≤ s − p

> Measure between the nearest edges. The far edges give the ceiling.

[YM15.gapInterval · integer grid, scaled by 10¹¹](One_Tension_v1_9.lean)

The floor test requires $r-q≥3d$. The intervals [0,1] and [2,3] expose the previous error. Their widest difference is 3, yet the guaranteed difference is only 1. The executable rejects a floor of 1.5 here and accepts exact equality on [0,1] and [2.5,4].

## 3 · Excitation and persistence in this same model

Let $\Omega=\psi_0$, $v=(W-\langle\Omega,W\Omega\rangle)\Omega$. This vector has finite norm and is vacuum orthogonal. It cannot vanish because any eigenvector of multiplication by $\cos\theta$ would have to live on a level set of zero Haar measure. For any fixed $T>0$,

$$C_v(T)-C_v(2T)=\sum_{j\ge1}|\langle\psi_j,v\rangle|^2e^{-T(E_j-E_0)}(1-e^{-T(E_j-E_0)})>0.$$

At least one coefficient is nonzero. Every displayed time factor is positive. Also $C_v(T)\le e^{-3dT}\|v\|^2$. The two statements use the identical state, clock and generator. No electron mass, hot-start selection or auxiliary gap supplies this result.

**Extension with a controlled scope.** For any finite tensor product of independent copies, the energies add and the lowest positive energy above the product vacuum is at least the smallest individual bound. For a bounded self-adjoint perturbation of that sum with norm β the gap falls by at most $2\beta$, by the variational principle. A connected gauge lattice has shared links. The independent tensor product does not model those constraints automatically, and the perturbation estimate does not remain useful unless its margin stays positive.

## 4 · Exact executable certification

For a cut retaining $0,\ldots,M-1$, denote the leading block by A and the remaining operator by D. For trial energy x, $D-x\ge bI$ with $b=dM(M+2)-x>0$, by nonnegativity of the potential. The only coupling across the cut has magnitude t. Completing the square in the tail gives the exact effective leading form between

$$A-xI-(t^2/b)|e_{M-1}\rangle\langle e_{M-1}|\quad\text{and}\quad A-xI.$$

The positive tail adds no negative directions. The negative count of the uncorrected block bounds the full count from below. The corrected block bounds it from above. The determinant recurrence is $p_0=1$, $p_1=2t-x$, $p_{r+1}=(d r(r+2)+2t-x)p_r-t^2p_{r-1}$. The final corrected determinant subtracts $(t^2/b)p_{M-1}$. Integer scaling uses positive factors only.

Sign changes count negative eigenvalues by symmetric elimination. A zero internal determinant has nonzero neighbors of opposite sign by the recurrence, so skipping it has the same count as a small perturbation. Certification requires nonzero final determinants at both endpoints. If the upper count at L is at most i and the lower count at R exceeds i then $E_i$ lies in $[L,R]$. Bisection locates candidate endpoints. The full count bounds certify them. A failed lower check increases the cut or stops with an error. Subtract opposite endpoints to enclose the gap.

| g at a = 1 | Retained levels | Proven lower endpoint | Proven upper endpoint | Role or archived value |
|---:|---:|---:|---:|---:|
| 1.00 | 18 | 3.26909918549 | 3.26909918555 | Primary example |
| 0.40 | 45 | 3.89784157471 | 3.89784157477 | 3.897841575 |
| 0.20 | 90 | 3.97487026658 | 3.97487026664 | 3.974870267 |
| 0.10 | 180 | 3.99374196734 | 3.99374196740 | 3.993741967 |
| 0.05 | 720 | 3.99843699910 | 3.99843699916 | 3.998436999 |

These are rational enclosures of the untruncated one-cell spectrum. At g = 0.05 the 360-level start was insufficient for the requested precision. The 720-level check succeeded. The numbers alone do not prove the weak-coupling limit.

## 5 · Four-dimensional continuum restored from the ledger

**Correction to v1.** The earlier Mathic named the classical Electron Mathic and one spatial plaquette but omitted the existing four-dimensional quantum comparison field. This section restores SC106–SC108 and the associated R4/R5 arguments. It also restores the ledger's R6 test of compatibility. Four-dimensional spacetime, locality, the generator, a nonzero excitation and the collective gap have proofs within the declared scalar construction. The electron calibration is a separate classical result.

## T4 · Hold the physical lag

**V** · Scalar comparison and matched tick arithmetic · Receipt `spacetime`

Lean · `YM15.matchedLag`

### Lyric N04 · Persistence Candle · centered insertion

K = H − E₀I    v = (A − ⟨Ω,AΩ⟩I)Ω    C(u) = ‖exp(−uK/2)v‖²

> Tune out the vacuum hum. Give the note half the wait, then square what still rings. Keep the same clock for the encore.

*§§3 and 5 · SC142/144 · normalized vacuum, K ≥ 0, u > 0*

### Lyric N05 · Zeno · matched physical lag

aₙ₊₁ = aₙ/2    u = Nₙ aₙ = (2Nₙ)aₙ₊₁

> Twice the ticks, half the beat. Let the two hands land together. Keep the bump, the plane and the listening seat.

*B08 · L01–L02 · equal space and time spacing in this illustration*

### Lyric I04 · Euler’s Zipper • matched spectral matrix

Cᵢⱼ(u) = Σₙ exp(−u Eₙ) ψₙᵢ ψₙⱼ* in a positive transfer representation, with vacuum energy subtracted. Center each insertion. Use the same vacuum, generator, time units and lag for all entries. A continuous spectrum requires an integral.

> Start the ensemble on one clock. Each energy fades at its own rate. The off-diagonal voices remember who played together.

*[Blossier et al. · Eq. (2.1), arXiv:0902.1265](https://arxiv.org/pdf/0902.1265#page=3)*

### Lyric I05 · Eye of Witnesses • spectral projectors

For nonnegative self-adjoint K and finite-norm v, μᵥ(I) = ‖1_I(K)v‖² with 1_I denoting the indicator of the energy set I. Then ⟨v,g(K)v⟩ = ∫ g(E) dμᵥ(E) for bounded Borel g. Disjoint intervals give additive weights.

> Open one band at a time. Weigh the part of the probe that sings there. Join disjoint bands and their weights add.

*[Princeton MAT 520 · spectral calculus](https://web.math.princeton.edu/~shapiro/PDFs/teaching/MAT520_fall_2024/MAT520_Lecture_Notes.pdf#page=123)*

### 5.1 · Same Hilbert space, vacuum and time evolution

Use spacetime $x=(x^0,\mathbf x)\in\mathbb R^{1,3}$ with signature $(+---)$, in the original comparison units. Preserve every complete label $q$, even if two labels carry the same prime. For a nonempty family let $m_q=\log p_q$, $\alpha_q=p_q^{-1/2}$ and $m_*=\log p_{\min}>0$. The unit future shell is $V_+=\{u=(\sqrt{1+|v|^2},v):v\in\mathbb R^3\}$ with invariant measure $d\mu=d^3v/u^0$. Define

$$h=\bigoplus_q L^2(V_+,d\mu),\qquad \mathcal H_F=\Gamma_s(h),\qquad \Omega_F=(1,0,0,\ldots).$$

The one-particle action is $(U_1(a,\Lambda)f)_q(u)=e^{-i m_q u\cdot a} f_q(\Lambda^{-1}u)$. Measure invariance and the phase composition law give a unitary representation of the connected Poincaré group. Strong continuity follows first on finite-label smooth compactly supported functions by dominated convergence, then by density. Second quantization gives $U=\Gamma_s(U_1)$. On the n-particle sector its time generator is multiplication by

$$E_n=\sum_{i=1}^n m_{q_i}u_i^0,\qquad K_F=d\Gamma(m_q u^0),\qquad U((t,0),I)=e^{-itK_F}.$$

The maximal domain consists of vectors with $\sum_n\|E_n\psi_n\|^2<\infty$. Real multiplication is self-adjoint there. All finite sums of momenta lie in the closed future cone. In particular $E_n\ge n m_*$, so the only invariant ray at zero energy is the vacuum sector. Wavepackets in a least-prime species with shrinking support about $v=0$ show the threshold is sharp.

**Recursive extension.** For finite species and occupation cutoffs embedded by the natural inclusion J in a larger such space, the old space reduces the new generator. Each added sector contains at least one particle. Therefore, as forms,

$$K_{\rm larger}\ge J K_{\rm old}J^*+m_*(I-JJ^*).$$

The directed union is a form core by truncating the nonnegative sector sums. Hence $K_F\ge m_*(I-|\Omega_F\rangle\langle\Omega_F|)$ on the full completion. This is the ledger's collective-state result. No finite list of occupation tests is needed to justify the limit. The One Tension readout and this generator were defined separately.

### 5.2 · Local fields and joint correlations

For a Schwartz spacetime test f define $(k_q f)_r(u)=\delta_{qr}\alpha_q\widehat f(m_q u)$, with Fourier phase $e^{-ip\cdot x}$. On the common domain of finite-particle vectors set $\Phi_q(f)=a^*(k_q f)+a(k_q\bar f)$ with annihilation antilinear. The squared norm of the restriction is bounded by a Schwartz seminorm times the integral of a sufficiently high inverse power of $1+|v|$ against $d\mu$. Creation and annihilation on sector n have bounds $\sqrt{n+1}\|k_q f\|$ and $\sqrt n\|k_q f\|$ for their respective arguments. Thus the fields are operator-valued tempered distributions with the expected adjoint relation. Only finite label sums are used. The transformation rule for $k_q$ follows by change of variables in its Fourier integral, so the fields are covariant.

For real test functions the commutator is $2i\delta_{qr}\operatorname{Im}\langle k_q f,k_q g\rangle I$. Its kernel is proportional to the difference of the two frequency shells for mass $m_q$. It solves the Klein–Gordon equation with zero equal-time value and time derivative proportional to a point delta. Finite propagation speed, applied first to smooth localized initial data and then in the distributional limit, confines it to the light cone. Spacelike-separated fields commute. Deleting the two-particle intermediate sector would break the cancellation in the canonical commutator.

The covariance for real tests is $\delta_{qr}\langle k_q f,k_q g\rangle$. Odd vacuum moments vanish and even moments sum products over all pairings in their original operator order, by commuting annihilators to the right. Positivity is the squared norm of a polynomial acting on the vacuum. Smooth compactly supported shell data extend to smooth compactly supported momentum-space functions by a cutoff in the energy direction. Inverse Fourier transformation gives a dense set of one-particle vectors. Products generate dense symmetric tensors after lower-particle contractions are subtracted by induction, proving cyclicity.

**Joint continuum check.** One may approximate every covariance in a fixed finite list by the same Riemann grid of mesh $2^{-j}$ in v on expanding cubes $[-2^j,2^j]^3$. The integrands are continuous and rapidly decreasing. On a fixed compact cube the sums converge by uniform continuity. Outside it, a bound by $C(1+|v|)^{-6}$ controls both sums and integrals uniformly for mesh at most one by comparison with the integral over adjacent unit cells. Finite sums and products then give joint convergence of all listed moments. These are momentum quadratures for the scalar spacetime field. They do not replace the gauge lattice by a scalar theory.

### 5.3 · Explicit continuum Persistence Candle added in v1.1

Choose an admitted label with prime 2 for this example. Under the unitary chart $h_q\to L^2(d^3v)$ given by division by $\sqrt{u^0}$, choose the normalized wavepacket

$$f_*(v)=(3/2)^{3/2}\prod_{i=1}^3(1-|v_i|)_+.$$

Each one-dimensional squared tent integrates to $2/3$. This vector belongs to the one-particle sector by the density argument above. On its support $1\le u^0\le2$, so $s=e^{-E_1}=2^{-u^0}$ lies between $1/4$ and $1/2$. For $C(T)=\langle f_*,e^{-T K_F}f_*\rangle$ the same normalized state gives

$$C(1)-C(2)=\int |f_*|^2 s(1-s)\,d^3v\ge3/16.$$

This is an analytic lower bound in the ledger's comparison units. For a different admitted prime p the analogous bound is $p^{-2}(1-p^{-2})$. The executable measures the prime-2 packet. At mesh 1/64 its normalized quadrature returns $C(1)\approx0.45613705$, $C(2)\approx0.20898704$, difference $0.24715001$. The grid samples only the three independent momentum coordinates because the energy is fixed by the mass shell. The fields are defined on all four spacetime coordinates.

### 5.4 · Same-field check retained from R6

Section 2 gives normalizable positive-energy eigenvectors of the fixed plaquette generator K. In the Fock comparison field, fixing labels and all spatial momenta except the first reduces $E_n=\lambda$ to a sphere, a point or the empty set in three dimensions. Each has zero shell measure. Fubini and the sector direct sum therefore exclude positive-energy eigenvectors of $K_F$. The gap edge remains a spectral threshold.

An injective map intertwining both time evolutions at every t would send a positive-energy eigenvector of K to a nonzero eigenvector of $K_F$ with the same energy. This is impossible. The argument rules out that particular unchanged finite-to-continuum identification. A limit of finite theories can have a different spectral type. Exact record re-encoding under SC109 preserves the represented generator. SC142 transports a finite interacting generator to a cyclic space rather than proving it is $K_F$.

The retained task is to establish the required gauge-invariant curvature observables, state and dynamics together. The four-dimensional scalar results above are available in their full stated scope. The local gauge identification cannot be inferred from spacetime dimension or a matching gap alone.

**Provenance.** TRYX_YM_Formula_Inventory_L_261217_v3.csv, records REVISED_FIELD, R4_THEOREM_AND_STATUS, R5_THEOREM_AND_STATUS, R6_STATUS_RECONCILED, R6_SAME_FIELD_GAUGE_TEST, R6_DYNAMICS_CORRELATION_TEST, SC106–SC109 and SC142. The original field record is an internal archival reference. The packet estimate and grid controls in §5.3 are supplemental calculations.

## T5 · Calibrate the witnesses

**P** · Shell, cancellation and band examples · Receipt `lyrics`

Lean · `YM15.signedBalance`, `YM15.transportBand`

### Lyric I01 · Persistence Candle • static energy circulation

In SI vacuum, S = E × B / μ₀. The balance ∂ₜw + div S = −J·E permits a stationary, source-free region with div S = 0 and S ≠ 0. A charge and a magnet illustrate circulating flux. This extends the existing Maxwell entry with its static example.

> The meter holds steady while power turns the corner. Listen around the magnet for the current of energy.

*[Feynman, Leighton & Sands · II, §27, Fig. 27–6](https://www.feynmanlectures.caltech.edu/II_27.html)*

### Lyric I02 · Rukic mirror • centered dipole

B(r) = μ₀[3(m·r̂)r̂ − m]/(4πr³) for an ideal dipole away from the origin. For a localized real source this is the dipole approximation. Under inversion B is even. A centered Coulomb field is odd. On the equator m·r̂ = 0.

> Cross the center. The dipole keeps its direction, the charge field turns around. At the equator the radial term goes quiet.

*[University of Wisconsin · Physics 322, magnetic dipole field](https://pages.physics.wisc.edu/~djchung/phys322/322-2026S-midterm2-formula-sheet.pdf#page=5)*

### Lyric D01 · S1 • stationary charge and dipole

Take q ≠ 0, m ≠ 0 along Y and 0 < b < R. Substitute I02 and E = q r̂/(4πε₀r²) into I01. The radial term drops out, leaving S = q(m × r̂)/(16π²ε₀r⁵). Thus S·r̂ = 0. The field energy on the fixed shell is finite and constant. Inversion reverses S.

> Let the charge point outward and the magnet set the axis. Power circles the shell. None of it crosses the sphere.

*[Feynman, Leighton & Sands · II, §27, Fig. 27–6](https://www.feynmanlectures.caltech.edu/II_27.html)*

### Lyric D02 · S1 • exact spool calibration

Choose a full planar annulus through the dipole axis, b ≤ r ≤ R, and duration T. Its halves have opposite signed flux. Define G = (T/2) ∫ |S·n| dA. The angular integral of |sin θ| is 4 and ∫[b,R] r⁻⁴dr = (b⁻³ − R⁻³)/3. Hence G = |q||m|T(b⁻³ − R⁻³)/(24π²ε₀) joules. A concentric sphere instead gives G = 0.

> Cut through the axis. One half sends, one half returns. Count the unsigned crossing once and the spool keeps the passage.

*[Feynman, Leighton & Sands · II, §27, Fig. 27–6](https://www.feynmanlectures.caltech.edu/II_27.html)*

### Lyric D04-L · Fourth Witness • scalar cancellation

For the same P = 1_[0,R] (K) and T = exp(−uK/2)P, put x = T E°_f Ω, y = T B°_f Ω using the V96 site shares. Let p = ‖x‖², q = ‖y‖², h = Re⟨x,y⟩. Then h² ≤ pq and ‖x ± y‖² = p + q ± 2h. Equal norms with h = −p give zero sum and difference norm squared 4p. At f = 1 the vacuum supplies x = −y. Local weights need their own proof.

> Two equal voices can silence the sum. Reverse one lead and the difference rings with four times one voice’s squared strength.

*TRYX · YM2.3, V66 / V108*

### Lyric D05-L · Zeno’s Pizza • exact B08 band enclosure

Fix u > 0. Partition [0,Rₐ] into disjoint intervals Iₖ with endpoints lₖ,rₖ. Use left-closed, right-open intervals and include Rₐ in the last one. For mₖ = μᵥ(Iₖ), monotonicity gives Σ exp(−u rₖ)mₖ ≤ C_low ≤ Σ exp(−u lₖ)mₖ. With certified weight intervals use the lower weights on the left and upper weights on the right. Round outward. Never substitute counts of modes for their probe weights.

> Slice the band once at each edge. The right edge gives the softer reading, the left the louder. Carry the weight with each slice.

*[Princeton MAT 520 · spectral calculus](https://web.math.princeton.edu/~shapiro/PDFs/teaching/MAT520_fall_2024/MAT520_Lecture_Notes.pdf#page=123)*

### Lyric D06-L · Persistence Candle • uniformity criterion

Set W = Σ exp(−u lₖ)mₖ in D05-L. If every band width is ≤ 1/u, then exp(−1)W ≤ C_low ≤ W. Proof: exp(−u rₖ) ≥ exp(−1) exp(−u lₖ) on every band. Thus for exact masses, uniform boundedness of W and C_low are equivalent across the intended meshes and boxes. A sufficient input on bands starting at k/u is mₖ ≤ A(1+k)ᵖ with common A,p ≥ 0, since Σ exp(−k)(1+k)ᵖ converges.

> Keep each slice within one inverse lag. The two readings stay within a factor of e, however many slices you lay down.

*[Princeton MAT 520 · spectral calculus](https://web.math.princeton.edu/~shapiro/PDFs/teaching/MAT520_fall_2024/MAT520_Lecture_Notes.pdf#page=123)*

## 5.5 · Q1 campaign reconciliation — axioms and short distances

**Correction.** The earlier checklist combined two different questions. The Q1 record already contains a four-dimensional axiomatic comparison field and several distinct short-distance results. Section 5.1–5.4 retains the field proof. This revision restores the corresponding Q1.c calculations and their source restrictions. The remaining identification concerns the common interacting theory. The original Q1 series supplies the requirements throughout.

| Q1 evidence | Location and content |
|---|---|
| Hilbert positivity, field distributions, invariant domain | §§5.1–5.2, with finite species sums and a common finite-particle field domain |
| Poincaré covariance, positive energy, vacuum uniqueness and cyclicity | §§5.1–5.2, in the same scalar Fock representation |
| Spacelike locality and mixed vacuum correlations | §5.2, causal commutator and Wick pairing argument |
| Collective gap and a nonzero continuum witness | §§5.1 and 5.3, scalar generator and prime-2 example |
| Gauge invariance, plaquette dynamics and finite time translations | §§1–3 and the Ward accounting below |
| Short-distance ratios, local products and trace benchmarks | Q1.c imports below, with their channels and limits distinguished |

## T6 · Compare short distances

**A** · Ward, prism, Wick and composition controls · Receipt `short_distance`

Python replay only.

### Lyric I03 · Fourth Witness • Yang–Mills energy flow

Use c = 1, canonical kinetic normalization and an orthonormal color basis. Energy density w = ½ Σₐ (|Eᵃ|² + |Bᵃ|²). Energy flux j = Σₐ Eᵃ × Bᵃ. With an overall kinetic prefactor, multiply both by it. Contract color before taking a magnitude. Local gauge rotations preserve the color inner product.

> Pair each electric voice with its magnetic partner. Mix the colors first. Read the strength of the chord after they meet.

*[University of Cincinnati · Yang–Mills Fields, (4.3.6–8)](https://homepages.uc.edu/~vazct/lectures/claf.pdf#page=141)*

### Lyric D03 · Shield • bound on classical passage

I03 gives |j| ≤ Σₐ |Eᵃ||Bᵃ| ≤ w by the triangle inequality and 2xy ≤ x²+y². In SI vacuum |S| ≤ c w. Consequently G ≤ (c/2) ∫∫Σ w dA dt in SI. This requires a controlled surface integral. A bulk energy bound alone does not supply it.

> Put the shield where the flux crosses. The energy on that surface sets the ceiling for the passage.

*[University of Cincinnati · Yang–Mills Fields, (4.3.6–8)](https://homepages.uc.edu/~vazct/lectures/claf.pdf#page=141)*

### Lyric I06 · Perception Candle • gauge-covariant smoothing

In the gauge-covariant flow convention ∂ₜBμ = DνGνμ with Bμ(0) = Aμ. Here Bμ is a flowed connection. Flow time t has units of length squared and differs from physical lag u. Positive flow time regulates local products under the stated renormalization hypotheses.

> Smooth the score at a chosen scale. Keep the stopwatch on its own stand. Flow time carries square units of length.

*[Lüscher & Weisz · arXiv:1101.0963](https://arxiv.org/abs/1101.0963)*

### Lyric I07 · Hamilton • matching the stress tensor

At positive flow time form Uμν = GμαᵃGναᵃ − δμν GρσᵃGρσᵃ/4 and ℰ = GρσᵃGρσᵃ/4 in Euclidean conventions. The small-flow-time construction combines Uμν and the vacuum-subtracted scalar with separate matching coefficients. A plane component alone does not fix the full tensor.

> Give the traceless voice and the vacuum-cleared scalar separate faders. Match them both before calling the mix complete.

*[Suzuki · arXiv:1304.0533](https://arxiv.org/abs/1304.0533)*

### Finite compact energy accounting

In the periodic gauge calculation write $H=\sum_\ell T_\ell+\sum_p V_p$, with the ledger's link kinetic and face potential terms. Allocate half a link contribution to each endpoint and a quarter of a face contribution to each corner. Their site sum is exactly H. On the smooth common core put $I_{\ell p}=i[T_\ell,V_p]$. Expanding $i[H,h_x]$ gives

$$i[H,h_x]=\sum_{\ell\subset p}
(\tfrac14\mathbf1_{x\in p}-\tfrac12\mathbf1_{x\in\ell})I_{\ell p}.$$

The other commutators vanish because the link Casimirs commute among themselves, the potentials are multipliers and disjoint terms commute. Each coefficient sums to zero over x. Inserting a time-ordered observable adds its equal-time commutator contact by differentiating the ordering step. The integrated contact is generated by H. This is the finite time Ward identity. The compact prism check verifies all 84 incidence coefficients on 21 faces and detects a missing corner share. It does not compute a continuum spatial momentum density.

### Matching the same observable at three distances

Set $F(r)=r^8 C(r)$ for a specified connected correlation. At nonzero denominators use

$$D(r;2)=256 C(2r)/C(r),\qquad D(r;2)D(2r;2)=4^8 C(4r)/C(r).$$

The middle reading must be identical in both factors. The code tests 12 exact triples and deliberately replaces that reading. The archive's two-distance prism itself uses distances 2 and 4 in lattice units. Those two points alone cannot test a three-distance composition.

| Archived calculation rerun on the 1 × 1 × 4 prism | Returned interval |
|---|---|
| Compact plane response, normalized ratio divided by $k^4$, $k=10^{-24}$ | [0.008351251485, 0.008351251486] |
| Plane response, weak-coupling limiting ratio | [0.160743745032, 0.160743745033] |
| Full trace benchmark, weak-coupling limiting ratio | [0.13817398123, 0.13817398141] |

The last two intervals are disjoint. A common geometry does not permit substituting one channel for the other. These are fixed-prism calculations. The ledger also gives a different compact sequence (V88) approaching the Gaussian two-distance expansion with spatial refinement and volume growth. That sequence permits gaps tending to zero. Its ratio cannot establish a simultaneous positive gap on the intended trajectory.

### Local product expansion retained from the Q1.c import

In the quadratic plane-12 reference let $G(r)=1/(\pi^2r^4)$ be the covariance per color at the recorded separation. Write $O=\sum_b :(B^b)^2:$, $y_\pm=y\pm r\mathbf e_3/2$ and $d_A$ for the number of colors. Wick contraction gives an identity term $2d_A G^2$, a bilocal term $4G\sum_b:B^b(y_+)B^b(y_-):$ and the normal-ordered quartic block. For fixed Wick insertions smeared a positive Euclidean distance from the midpoint neighborhood, the remaining contractions are smooth. The bilocal product is even, with second-order coefficient $Q_6/4$, where

$$Q_6=\sum_b(:B^b\partial_3^2 B^b:-:(\partial_3 B^b)^2:).$$

A fourth-order Taylor remainder multiplied by $G$ stays bounded, as does the quartic block in these tests. Hence in these separated Gaussian correlations,

$$O(y_+)O(y_-)=\frac{2d_A}{\pi^4r^8}I+\frac4{\pi^2r^4}O(y)+\frac1{\pi^2r^2}Q_6(y)+O(1).$$

The 625 exact polynomial checks test the coefficient and odd-term cancellation. The bounded remainder follows from the smoothness argument. The SU(2) finite prism, this quadratic curl model and the scalar field of §5 are separate calculations.

### A direct short-distance discriminator

The Q1.c stress-trace benchmark uses $F_\Theta=r^8 C_\Theta(r)$ and $L=\log(1/(r\Lambda))$ for a fixed positive reference scale. In its recorded convention the perturbative target is $L^2 F_\Theta\to 3d_A/\pi^4$ with two-distance ratio $1+2\log(2)/L+O(\log L/L^2)$. These are comparison targets. The scalar and gauge normalizations cannot be interchanged.

For the §5 scalar species at positive Euclidean time separation r, the shell integral gives, with $m=\log p$ and $z=mr$,

$$W_E(r)=\frac{4\pi\alpha^2}{m^2 r^2}\int_z^\infty e^{-s}\sqrt{s^2-z^2}\,ds.$$

This follows by radial integration and $s=mr u^0$. The inequalities $s-z\le\sqrt{s^2-z^2}\le s$ bound the integral between $e^{-z}$ and $(1+z)e^{-z}$, both tending to one. For the Wick fourth power the two-point function is $24W_E^4$. Thus its scaled correlation tends to the positive constant $24(4\pi\alpha^2/m^2)^4$. The trace benchmark instead has scaled correlation tending to zero. Both can exhibit the canonical eighth power and a limiting ratio of one. **A fixed nonzero rescaling of this particular Wick fourth power cannot supply the recorded stress-trace asymptotic.** This excludes only that substitution. It says nothing adverse about a different renormalized composite, an interacting limit or another native realization.

The executable counts the 2, 8, 24 and 1,728 permitted labelled pairings for quadratic two- and three-point and quartic two- and three-point tests. The limiting argument above is analytic.

**Source trail.** Q1_Attack_Contract_v6.md lines 17–18, 46–48, 78 and 101–107. Inventory v3 entries 144–150, 156–159 and 190–195, the compact diagonal control, the full trace prism, the quadratic product expansion and R6_DYNAMICS_CORRELATION_TEST. The three original Python prism sources are included in the executable. Historical references supply evidence without adding campaign requirements.

## 5.6 · Pizza Party — Q1.f and every compact connected simple gauge group

**The common result.** On a fixed finite gauge graph with a cycle, the same construction gives a vacuum, a nonzero physical excitation and a strictly positive spectral gap for every compact connected simple Lie group G. This includes arbitrarily high classical rank and exceptional groups. The ledger already contains this argument in E9. Here we also derive an explicit comparison bound and show which central quotients inherit a bound. Section 2's stronger character-shift estimate remains specific to one SU(2) plaquette.

## T7 · Address the group

**V** · Finite rank and center checks · Receipt `finite_coverage`

Python replay only.

### Lyric N07 · Pizza Party · independent lifts

(a,b,a−b) on the center subgroup. Descent requires a = b = 0 there.

> Mute the shared string. Now touch each outside string alone. A chord that survives every lift can travel to the quotient.

*§5.6 · two face characters in additive charge notation*

### One graph construction

Fix a finite oriented graph with edge set E and vertex set V. Put $X=G^E$ with normalized product Haar measure $dx$. Vertex frames act on each link by $U_e\mapsto h_{s(e)}U_e h_{t(e)}^{-1}$. Averaging over vertex frames projects orthogonally onto the invariant subspace of $L^2(X)$. Holonomy transforms by conjugation at the loop base because internal frames cancel, including along a subdivision. Take a faithful finite-dimensional unitary representation $\rho$ of the **actual group** and define $W_p=\operatorname{Re}\operatorname{tr}\rho(U_p)/\dim\rho$. Taking the real part ensures self-adjointness even for complex characters.

For a positive bi-invariant metric use the positive link Casimirs $C_e=-\Delta_e$ and

$$H=\sum_e a_e C_e+V,\qquad V=\sum_p b_p(1-W_p),\qquad a_e>0,\quad b_p\ge0.$$

There is no restriction on the number of shared edges. Each link is a single variable even when it belongs to several faces. The potential is smooth and bounded between zero and $2\sum_p b_p$. The elliptic product kinetic operator on compact X has compact resolvent, preserved by this bounded potential. Gauge invariance makes the physical subspace reducing. The lowest eigenfunction can be chosen nonnegative by taking the absolute value in the variational problem. Elliptic regularity and the strong maximum principle on connected X make it smooth and strictly positive. Normalize it as $\psi$.

### Recursive accounting with all interaction terms retained

Expand the kinetic form of $\psi f$ and integrate the cross terms by parts using $H\psi=E_0\psi$. For smooth f, and then by form closure,

$$\langle\psi f,(H-E_0)\psi f\rangle=\int_X \psi^2\sum_e a_e |\nabla_e f|^2 dx.$$

The left side is understood in the quadratic-form sense. Vanishing energy forces f constant, establishing uniqueness. Every frame preserves the positive normalized ground state, so it is physical. Let $m=\min_X\psi>0$, $M=\max_X\psi$ and let $\lambda_G>0$ denote the first positive Casimir eigenvalue on G in this metric. The product Haar Poincaré constant in gap units is $\gamma=\lambda_G\min_e a_e$, since product eigenvalues add. For $\psi f$ orthogonal to $\psi$, its squared norm is the minimum of $\int\psi^2|f-c|^2dx$ over constants c. This is at most $M^2$ times the flat Haar variance. The displayed energy is at least $m^2$ times the flat kinetic form. Consequently

$$\boxed{\Delta_{G,\Gamma}\ge \gamma(m/M)^2>0.}$$

This holds on the full physical excited sector at this graph, including superpositions. The bound involves the interacting ground state. No ground-state ratio is inferred from the center counts. The single-cell bound and this bound use different estimates of the same type of spectral quantity.

A simple cycle contains an edge traversed once. Haar variation of that edge gives every cycle holonomy. The faithful real trace takes its maximum one at the identity and is nonconstant, so $v=(W_p-\langle W_p\rangle_\psi)\psi$ for such a cycle is a nonzero physical vector orthogonal to the vacuum. As in §3, $C_v(T)-C_v(2T)>0$ for every $T>0$. The cycle is necessary for this argument. A tree alone has no such excitation.

### Central quotients — exactly what travels

Write $G=\widetilde G/Z_0$ for a central subgroup of the simply connected cover. The connected compact simple classification covers the A, B, C and D families and the five exceptional types. A representation descends exactly when every element of $Z_0$ acts trivially. A faithful representation of G pulled back to the cover has kernel $Z_0$. The adjoint representation alone need not distinguish remaining central elements.

Use the quotient metric induced by the cover. Pulling a function back edge by edge is an isometry of Haar spaces onto the subspace invariant under independent $Z_0$ translations of each link. It preserves gauge invariance in both directions because each vertex frame lifts. The Laplacians intertwine by local isometry. For a potential pulled back from G, multiplication also intertwines. These statements extend from smooth functions by closure. The cover ground state is invariant under each independent central translation by positivity and uniqueness, so its energy is the quotient ground energy. Restricting the excited Rayleigh quotient to a smaller set gives

$$\Delta_{G,\Gamma}(V)\ge\Delta_{\widetilde G,\Gamma}(V\circ\pi^E).$$

Successive quotients compose when the metrics and potentials are compatible. A bound inherited this way must use the indicated pulled-back potential. For example, the fundamental SU(2) half-trace changes sign under the nontrivial center element and does not descend to SO(3). The one-cell number from §4 cannot be inserted unchanged for that quotient.

## T8 · Test descent

**P** · Quotient and weighted variance examples · Receipt `pizza`

Python replay only.

### Lyric N06 · Pizza Party · graph comparison

Δ(G,Γ) ≥ γ(m/M)²

> Listen for the softest part against the loudest. Square their ratio. Keep the graph name on the note you can guarantee.

*§5.6 · γ is the kinetic comparison gap and m,M bound the positive ground state on this graph*

### Executed two-square challenge

Consider a product of two face characters on adjacent squares, with center charges a and b. Each exterior edge carries the corresponding charge up to sign. The oppositely traversed common edge carries $a-b$. Invariance under independent changes of lift on all seven edges is equivalent to both a and b annihilating $Z_0$. Testing the common edge alone accepts any pair with equal restricted charges. In SU(2) modulo its center, two fundamental characters cancel their signs on the common edge but flipping one outer lift reverses the product. This is the reason for retaining the full joint record.

| Cover type | Rank/subgroup cases | Ordered charge pairs | Descend | Blocked | False accepts using shared edge alone |
|---|---:|---:|---:|---:|---:|
| A | 51 | 6,251 | 2,111 | 4,140 | 658 |
| B | 30 | 120 | 75 | 45 | 15 |
| C | 28 | 112 | 70 | 42 | 14 |
| D | 53 | 848 | 329 | 519 | 147 |
| E₆, E₇, E₈ | 5 | 27 | 16 | 11 | 3 |
| F₄ | 1 | 1 | 1 | 0 | 0 |
| G₂ | 1 | 1 | 1 | 0 | 0 |
| **Total** | **169** | **7,360** | **2,603** | **4,757** | **837** |

The program takes standard center types as inputs. Classical ranks tested were A₁–A₁₆, B₂–B₁₆, C₃–C₁₆ and D₄–D₁₆. These are subgroup cases, not a count of nonisomorphic theories. The earlier 7,360 center-element pairs and the present 7,360 character pairs are different checks on sets of equal size. The 1,372 rational weighted-variance examples test the measure comparison. They do not simulate a gauge spectrum.

**Scope of the return.** The finite-graph proof does not use the rank cutoff. A family of finite positive bounds may approach zero under refinement or volume growth. Here $m/M$ and the coefficients depend on the graph. A uniform positive right side would suffice for that lower-bound step given a compatible continuum passage. It is not necessary to use this estimate or one universal constant across groups. The remaining Q1.f question concerns the same four-dimensional interacting theory for each G.

**Source trail.** Inventory v3 entries *General classical construction*, *General finite quantum construction*, *Later finite-H4 closure* and *Locked M6 disposition*, including YM.E9.CLASSICAL and YM.E9.FINITE_QUANTUM. Q1 contract v6, coverage row. [MIT 18.755, classification of connected compact groups](https://ocw.mit.edu/courses/18-755-lie-groups-and-lie-algebras-ii-spring-2024/mit18_755_s24_lec17.pdf) and the center reference in the source list. The explicit variance comparison, compatible quotient inequality and seven-edge checks are included in this revision.

## T9 · Challenge the floor

**A** · Three finite controls and return to the recorded input · Receipt `adversarial`

Lean · `YM15.independentFloor`, `YM15.twoSquares`, `YM15.trialArithmetic`, `YM15.periodicTrial`

### Lyric N08 · One Tension · vacuum trial

4 − (1/192 + 767/192)/(769/768) = 4/769

> Keep the crossing in the mix. Lift the trial voice just above the drone. Measure the space it leaves below the fourth beat.

*§5.7 · periodic SU(2) trial in fundamental-link units*

## 5.7 · Three adversarial returns

### A1 · Independent copies

Take a finite tensor product with additive excitation energies. Every occupied product eigenstate has at least one contribution at least the single-copy gap. Exciting just one factor attains that gap. The independent ground-state ratio may decay exponentially even when this exact gap stays fixed. The executable enumerates one through nine two-level factors. Lean proves the lower bound for any finite list satisfying the occupancy hypotheses.

### A2 · Two squares sharing a link

Section 6 gives the fixed-vector proof behind the source-free endpoint rule used here.

In A2 and A3 the fundamental SU(2) link costs one unit. The link cost at twice-spin $n$ is $n(n+2)/3$. On a simple bipartite graph a nonempty gauge-invariant spin network has no vertex with just one nontrivial incident representation, since such a representation has no invariant vector. Its support contains a cycle of length at least four. The constant has kinetic energy zero, and the first excited kinetic energy is at least four. A fundamental square attains four.

For the two squares the three paths have lengths 3, 3 and 1. The shared channel has twice-spin $k=|i-j|,|i-j|+2,\ldots,i+j$. The first kinetic readings are 0, 4, 4, 6. The scan uses $0\le i,j\le5$. The cycle argument supplies the lower bound beyond the scan. With $V=b\sum_p(1-W_p)$, $W_p$ the fundamental half-trace and $b=1/4$, positivity and min–max give $E_1\ge4$. The constant trial has mean potential $2b$ by Haar centering. Hence $E_0\le1/2$ and $\Delta\ge7/2$. The Lean statement uses doubled energies.

### A3 · Periodic spatial slice

Use the $4^3$ periodic spatial lattice, 192 links, 192 elementary squares and $b=1/48$. Set $X=\sum_p W_p$ and take product Haar expectation. Flipping one link by the central sign kills an odd occurrence. Each square is centered, distinct squares are orthogonal, and each half-trace has second moment $1/4$ by character orthogonality. No symmetric difference of two distinct square boundaries is a third square, as the incidence check verifies. Repeated indices also leave odd incidence in the cubic moment. Thus

$$\langle X\rangle=\langle X^3\rangle=0,\qquad s=\langle X^2\rangle=48.$$

Each square has kinetic energy four. For $f=1+tX$, $t=1/192$, the squared norm, kinetic numerator and potential numerator are respectively

$$1+t^2s=769/768,\qquad 4t^2s=1/192,\qquad 4(1+t^2s)-2bts=767/192.$$

Consequently $E_0\le3072/769$ and $E_1\ge4$, giving $\Delta\ge4/769$. Dropping the signed cross term destroys this positive certificate. In the orthonormal pair $1,X/\sqrt{s}$ the compressed Hamiltonian has diagonal entries 4 and 8 and off-diagonal entry $-b\sqrt{s}$. Its lower eigenvalue gives the stronger trial bound

$$\Delta\ge\sqrt{4+1/48}-2.$$

The receipt verifies improvement by exact squaring. Lean checks the rational arithmetic and implication from the energy inequalities. All three returns concern the specified systems. The periodic result uses one spatial size and one coupling.

### Return to the campaign records

SC106–108 supply the four-dimensional scalar comparison in §5. SC109 transports an existing generator by unitary change of representation, K′ = UKU*. SC142 identifies the finite composite on its cyclic space with H = J* K J − E₀I in that record’s notation. SC144 carries its finite products through time. SC143 bounds the perturbed gap below by γ − 2β for a simple isolated ground state and a bounded self-adjoint perturbation of norm β < γ/2.

Section 5.4 explains why the positive point spectrum of the fixed cell prevents exact unchanged time transport into the scalar comparison. That argument leaves a changing sequence of cells open. The next section collects the results by system and observable.

## 6 · Results by research question

### Answered question · Confinement

**Does Q1 require a separate proof of confinement? No.** The six original campaign requirements stand. Confinement carries no independent score and cannot change the verdict on Q1.e or Q1.f.

**What the Mathic already establishes.** In the source-free finite graph of §§5.6–5.7, suppose exactly one nontrivial irreducible link representation meets a vertex. Every other incident factor is trivial. Gauge invariance requires the tensor at that vertex to belong to the fixed subspace of the remaining representation $V$ or its dual. For either orientation,

$$V^G=\{v\in V : \rho(g)v=v\text{ for all }g\in G\}=\{0\}.$$

Indeed, a nonzero fixed vector would span a trivial subrepresentation, contradicting irreducibility and nontriviality. Thus a nonzero physical spin network cannot have a lone nontrivial endpoint at that vertex. On the simple bipartite graphs of §5.7 this forces any nonempty support to contain a cycle of at least four links. That is where the result enters the energy estimate.

**What the two questions measure.** Q1.e asks whether the Hamiltonian has an empty spectral interval directly above the vacuum. The endpoint argument concerns which states gauge invariance permits. It gives no distance-dependent energy estimate for a pair of external color sources. No dynamical confinement theorem is claimed here.

**Source record.** Checklist V116, *Parked or withdrawn branches — no new checklist item*, and *prime_field_assembly/JAFFE_WITTEN_REVIEW.txt*, item 5, retained in Formula Inventory L v3. Jaffe and Witten list confinement among possible extensions in [Quantum Yang–Mills Theory, §5, p. 6](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6). The scope check in the receipt verifies the six headings and this recorded answer. It makes no physics determination.

### Local closure and comparison across scales

On the open square, the shift and the min–max argument close the spacing question for every ordered pair. The independent spectral count measures the first gap. Each of the following comparisons specifies the system whose energy or correlations enter the calculation.

| Question | Result | System and conditions |
|---|---|---|
| Q1.a · Preparation | Two matched preparations agree under gauge rotation. Five adverse controls separate them from invalid inputs. | Finite SU(2) simulator with matched inputs |
| Q1.b · Persistence | Section 5 constructs a common vacuum, time evolution and joint correlations in four dimensions. | Scalar comparison field |
| Q1.c · Field identity | Section 5.5 tests short-distance ratios and the Ward identity. The stress-trace asymptotic distinguishes the scalar fourth power from its gauge counterpart. | Fixed normalizations and specified observables |
| Q1.d · Excitation | Sections 3 and 5.3 exhibit an excited eigenstate and a wave packet approaching threshold, respectively. | One open square and the scalar field |
| Q1.e · Gap | The shift bounds every level spacing. The coupled examples give lower bounds of 7/2 and 4/769. The scalar threshold is exact. | Open square, two adjacent squares and periodic lattice at the stated coefficients, and the separate scalar model |
| Q1.f · Coverage | The ground-state comparison applies to compact connected simple groups, including central quotients. | Each fixed finite graph with an excited sector |

The interacting continuum question asks for the same gauge observables through refinement and volume growth, with a positive lower bound across the limiting excited sector. The [original contract assessment](One_Tension_Mathic_v1_9.md#original-q1-verdicts) records the six acceptance decisions under Q1 v6.

The 7,488 exact signed shift checks included 7,440 cases with a nonzero remainder. The other 48 were supported only at address zero, where the remainder vanishes. The independent expansion of the quadratic form agreed in all cases.

The center check covers 169 rank and subgroup cases with conventional center types as inputs. The finite fifth-root experiment uses joint eigenpair addresses to recover 195 translated classes. The one-cell Hamiltonian is distinct from the prior finite preparation simulator. No model correspondence is implied by placing their checks in one program.

## 7 · The shared-link derivative

The proof in §5.6 includes shared links but leaves its ground-state ratio graph dependent. To study how the shift itself acts on two adjacent open squares, reduce by a spanning tree and keep both loop holonomies modulo **simultaneous** conjugation. The shared link differentiates both variables. Write the reduced form as $q_2$ and compute the change of its mixed derivative term under an addressed shift. The present proof succeeds because the one-cell off-diagonal term is unchanged. The coupled case must show exactly which signed terms survive. A shift of one index in an infinite two-index array can have infinite codimension, so the finite-codimension proof cannot simply be copied. A different sufficient argument is welcome. This is a route within Q1.e.

## Run and sources

- Run `python3 -B One_Tension_Mathic_v1_9.py` with Python 3.9+ and a C++17 compiler named `c++`. It compiles the included finite coupling in temporary storage. For pure Python use `--continuum` for §5 alone or `--spectral` for the one-cell core. Use `--short-distance` for §5.5 alone. Use `--pizza` for §5.6, the witness tests and quotient checks. The default runs all computational controls. Only --verify reads the score and invokes Lean. The default computational replay requires no network, external Python packages, proof files or separate parent receipt.
- One_Tension_Receipt_v1_9.json records exact endpoints as decimal strings, the control counts, the finite preparation, coverage checks and the separate spacetime section. Its 4,608 commutator cases, 343 boosts and 1,023 dyadic interval checks are finite regressions. The proof of locality and completion is analytic. Invalid assertions stop the run. The paper supplies the infinite-dimensional proof.
- Internal records used include Q1_Attack_Contract_v6.md, the 16 December papered replay plan, V5 H11 source check, K Fourth Witness v2, the 10 December matched coupling, and the December 17 inventory v3 entries *Independent one-plaquette control*, *M3 volume-uniform local energy bound and compact ratio*, *One-Tension normalization and shared branch floor* and *Recursive gap and ground-state stability*. The executable includes the original six preparation files as source strings.
- External references for conventions and scope include [SU(2) representations, Appendix E](https://www.math.nagoya-u.ac.jp/~richard/teaching/s2018/Ref6.pdf), [Jaffe and Witten, Quantum Yang–Mills Theory, §§3–4](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf) and [Conrad, Centers of simply connected semisimple groups](https://math.stanford.edu/~conrad/210CPage/handouts/centers.pdf).
