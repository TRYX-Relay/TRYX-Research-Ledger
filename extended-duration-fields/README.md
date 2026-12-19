# Extended Duration Fields
*The Fermata of Recursive Persistence and the Yang–Mills Mass Gap*

**Virgil Lee Gattenby** · Independent researcher · Kenai, Alaska, USA  
Preprint v2 · 18 December 2026 · lgattenby@gmail.com

[Read the paper](Extended_Duration_Fields_Preprint_v2.pdf) · [Open the MATHIC](One_Tension_v1_9/One_Tension_Reader_v2.md) · [Open YM6b 2.15](YM6b_2_15_Preprint_v2.html) · [Inspect the Lean proof](One_Tension_v1_9/One_Tension_v1_9.lean) · [Check the receipt](One_Tension_v1_9/One_Tension_Receipt_v1_9.json)

**Public review · MATHIC v1.9 · YM6b 2.15** · [Final verification](FINAL_AUDIT_v1_9.md) · [Paper-to-proof map](One_Tension_v1_9/One_Tension_Reader_v2.md#from-the-paper-to-the-proof)

Insert a zero at the beginning of a sequence. Every amplitude moves one place. What happens to the difference at the left boundary?

On one open SU(2) square, that difference moves with the sequence. The magnetic energy stays fixed. The electric energy increases. Theorem 1 gives a lower bound on the spacing of the ordered energy levels, counted from zero with multiplicity.

$$
E_{j+k}-E_j \ge \frac{g^2}{2a}\,k(k+2), \qquad g,a>0,\quad j,k\in\{0,1,2,\ldots\}.
$$

For the first step, the guarantee is $3g^2/(2a)$. I call it *One Tension*. At unit coupling and spacing, the guarantee is **1.5**. An independent calculation places the first gap between **3.26909918549 and 3.26909918555**.

**Local closure.** The shift proves the spacing bound for every pair of ordered levels on the open square. The proof keeps the entire character sequence. The independent count encloses the first gap in an interval of width $6 \times 10^{-11}$.

What happens when two squares share a link? In units of the fundamental link energy, the two-square gap is at least **7/2** at magnetic coefficient **1/4**. On the periodic $4^3$ lattice at coefficient **1/48**, the constant trial gives zero separation. Retaining the sign of the magnetic cross term raises the guaranteed separation to **4/769**. [See Propositions 8 and 9](Extended_Duration_Fields_Preprint_v2.pdf#page=25).

## Review and feedback

Please send comments to lgattenby@gmail.com with the paper page, result or stage and, for calculations, the version and inputs. The paper is a preprint available for independent review.

## Reading guide

| Question | Where to look |
|---|---|
| Why does the boundary matter? | [Pages 11–14](Extended_Duration_Fields_Preprint_v2.pdf#page=11) · Follow the two amplitudes in Figure 2. |
| How were the decimal places obtained? | [Page 15](Extended_Duration_Fields_Preprint_v2.pdf#page=15) gives the tail estimate. [Pages 29–30](Extended_Duration_Fields_Preprint_v2.pdf#page=29) give the four endpoint counts. |
| What changes when two squares share a link? | [Pages 25–28](Extended_Duration_Fields_Preprint_v2.pdf#page=25) · The same derivative acts on both loops. |
| What would expose an error? | [Pages 32–33](Extended_Duration_Fields_Preprint_v2.pdf#page=32) · Compare the seven challenges with the [computational record](One_Tension_v1_9/One_Tension_Receipt_v1_9.json). |
| Can I test the prediction? | [Pages 36–44](Extended_Duration_Fields_Preprint_v2.pdf#page=36) · Light, sound and mirror timing. |

*One Tension* also names the [v1.8 research record](One_Tension_v1_8/One_Tension_Mathic_v1_8.md) cited on page 45. The [MATHIC](One_Tension_v1_9/One_Tension_Reader_v2.md) gives the mathematical specification, formulas, sources and checks. In that record, TRYX names the working method and ENIAD orders the nine stages. Each stage records its inputs, operation, result and scope.

## Check the first gap

Run these commands from the folder containing this README. Keep the six files in `One_Tension_v1_9/` together. The short check requires Python 3.9 or later.

```sh
python3 -B One_Tension_v1_9/One_Tension_Mathic_v1_9.py --spectral > spectral.json
python3 - <<'PYTHON'
import json
with open("spectral.json") as f:
    rows = json.load(f)["spectral"]["enclosures"]
unit = next(row for row in rows if row["g"] == row["a"] == "1")
print(*unit["gap"])
PYTHON
```

Expected output

```text
3.26909918549 3.26909918555
```

The calculation retains 18 coordinates and bounds the omitted tail. At the four endpoints, the lower and upper counts agree.

| Level | Lower endpoint | Count below | Upper endpoint | Count below |
|---|---:|---:|---:|---:|
| Ground | 2.33323628208 | 0 | 2.33323628211 | 1 |
| First excited | 5.60233546760 | 1 | 5.60233546763 | 2 |

The nearest endpoints give the minimum. Subtract the upper ground endpoint from the lower excited endpoint. The farthest endpoints give the maximum.

Run `python3 -B One_Tension_v1_9/Check_Endpoints.py` for an independent check of all five reported intervals.

## What Lean proves

The [Lean source](One_Tension_v1_9/One_Tension_v1_9.lean) defines variational levels $L_j$ for a form on complex sequences. With nonnegative coefficients $d,t$, [`levelSpacing`](One_Tension_v1_9/One_Tension_v1_9.lean#L427) proves

$$
L_{j+k}-L_j \ge d\,k(k+2).
$$

The proof retains the left boundary and imposes no finite cutoff on the sequence length or indices. With $g,a>0$, [`oneSquare`](One_Tension_v1_9/One_Tension_v1_9.lean#L453) specializes the coefficients to $d=g^2/(2a)$ and $t=2/(ag^2)$.

The distinction between $L_j$ and $E_j$ matters. [`identify`](One_Tension_v1_9/One_Tension_v1_9.lean#L443) equates a proposed energy with its variational level **when supplied with matching lower and upper certificates**. The paper gives the Hamiltonian reduction and spectral argument. The Lean file does not construct the self-adjoint operator or its eigenbasis.

## Replay and verification

For all nine stages, install Python 3.9 or later and a C++17 compiler available as `c++`. The [driver](One_Tension_v1_9/One_Tension_Mathic_v1_9.py) writes JSON to standard output. Use a fresh output filename for each run to preserve earlier results.

```sh
python3 -B One_Tension_v1_9/One_Tension_Mathic_v1_9.py > replay.json
```

This runs the computational checks and records `lean_rerun` as false. The [ordinary replay](One_Tension_v1_9/One_Tension_Replay_v1_9.json) is an example. To read the formulas and sources in execution order, run the driver with `--lyrics`.

### Include the Lean check

The verified environment used Lean 4.34.0-rc2 and [Mathlib revision 85e3a25e](https://github.com/leanprover-community/mathlib4/tree/85e3a25e006c35636f0e53b0e9296caca2685bc0). The source imports Mathlib. The package supplies a single Lean module and relies on an existing Mathlib build.

With `lean` on your path and the compiled libraries available through `LEAN_PATH`, run

```sh
lean --version
python3 -B One_Tension_v1_9/One_Tension_Mathic_v1_9.py --verify > verification.json
```

If you use Lake, run the following from the root of your configured Mathlib project. Replace the example path with the absolute path to the driver.

```sh
lake env python3 -B /absolute/path/to/One_Tension_v1_9/One_Tension_Mathic_v1_9.py --verify > verification.json
```

Compare the output with the [v1.9 verification receipt](One_Tension_v1_9/One_Tension_Receipt_v1_9.json).

| JSON field | Expected result |
|---|---|
| `status` | `PASS_WITHIN_DECLARED_SCOPE` |
| `lean_rerun` | `true` |
| `lean.status` | `PASS` |
| `lean.declarations` | `34` |

The 18 December 2026 verification on Apple silicon reproduced the nine v1.8 stage outputs and 34 axiom reports using cached dependencies. Lean treated warnings as errors. The checker examined every axiom report and allowed only `propext`, `Classical.choice` and `Quot.sound`. Compiler metadata and floating-point readings may vary across hosts. The four T1 readings use an absolute comparison tolerance of $10^{-14}$.

## Stage concordance

The counts below apply to the verified v1.9 source. A zero means that this release assigns no Lean declaration to that stage. The assigned declarations cover particular statements within a stage.

| Stage | Paper | Lean declarations | Review target |
|---|---:|---:|---|
| T1 · Freeze preparation | 7 | 0 | Paired readings and five preparation controls |
| T2 · Recover the loop | 9 | 2 | Index recovery and ordered cancellation |
| T3 · Shift the signed form | 11 | 25 | Boundary, shift, variational spacing and interval arithmetic |
| T4 · Hold the physical lag | 16 | 1 | Matching the physical lag |
| T5 · Calibrate the witnesses | 18 | 2 | Signed balance and band transport |
| T6 · Compare short distances | 20 | 0 | Short-distance comparisons |
| T7 · Address the group | 22 | 0 | Finite-graph argument and center scan |
| T8 · Test descent | 23 | 0 | Descent under independent lift changes |
| T9 · Challenge the floor | 25 | 4 | Conditional floors and periodic trial arithmetic |

<details>
<summary>All 34 declarations by stage and namespace</summary>

- **T2** · `YM15` — `recover`, `zipper`
- **T3** · `YM15` — `signedEdge`, `shift`, `formShift`, `shiftFloor`, `gapInterval`
- **T3** · `OneTension` — `seam`, `relocate`, `electric`, `actualShift`, `actualFloor`, `boundaryControl`
- **T3** · `OneTension.Analytic` — `identify`, `oneSquare`, `edgeCut`, `tailSum`, `cutForm`, `formFloor`, `positiveMass`, `spectralSpacing`, `trialExists`, `lowerZero`, `levelBounded`, `transfer`, `levelSpacing`, `firstGap`
- **T4** · `YM15` — `matchedLag`
- **T5** · `YM15` — `signedBalance`, `transportBand`
- **T9** · `YM15` — `independentFloor`, `twoSquares`, `trialArithmetic`, `periodicTrial`

</details>

## Experiments

Download [YM6b 2.15](YM6b_2_15_Preprint_v2.html) and open it locally in a desktop browser. The [operator guide](YM6b_2_15_README.md) covers the walkthrough, forecast settings and measurement controls. In Forecast lab, choose Light, Sound or Mirror and save the prediction before running the simulated trials.

For an offline copy, [download the complete HTML tool](https://github.com/TRYX-Relay/TRYX-Research-Ledger/raw/refs/heads/main/extended-duration-fields/YM6b_2_15_Preprint_v2.html). GitHub displays source code in its file viewer.

Read the even phases first. Freeze the predictions for the odd phases. Then uncover the three readings and score them against the limits you set before the test. The [decision rule on page 38](Extended_Duration_Fields_Preprint_v2.pdf#page=38) requires independently calibrated contrast. A flat record can satisfy every sum.

| Appendix | Material |
|---|---|
| [A · Light](Extended_Duration_Fields_Preprint_v2.pdf#page=39) | Six windows across one fringe, dark and single-slit exposures, and the blocked-slit control. |
| [B · Sound](Extended_Duration_Fields_Preprint_v2.pdf#page=41) | [Download the stereo stimulus](One_Tension_Six_Phases.wav) · 25 seconds, 48 kHz, 16-bit PCM. Table 5 gives the playback times. |
| [C · Mirror timing](Extended_Duration_Fields_Preprint_v2.pdf#page=43) | Fit both directions with a free intercept and check drift with a stationary reflector. |

The digital sum checks the file. A microphone records the room. The preprint reports calculated predictions and digital checks. It contains no laboratory measurements from these proposed experiments.

## How the results fit together

Theorem 2 gives a positive comparison on each fixed finite graph with an excited sector. The comparison constant depends on the ground state. The four-dimensional scalar field supplies a separate exact threshold. Section C.1 asks what it would take to follow the same interacting gauge observables as the spacing shrinks and the volume grows.

## Edition history

Preprint v2 revises the abstract, exposition and result summary. The [original preprint](Extended_Duration_Fields_Preprint_v1.pdf), [verified v1.9 specification](One_Tension_v1_9/One_Tension_Mathic_v1_9.md) and [original YM6b](YM6b_2_15.html) remain available. Use the original specification when running the verifier. The reader edition follows the same calculations and links to v2. The archived verification report covers the original package.

## Citation

Virgil Lee Gattenby. *Extended Duration Fields: The Fermata of Recursive Persistence and the Yang–Mills Mass Gap*. Preprint v2, 18 December 2026.

Cite *One Tension* v1.8 for the original paper record and v1.9 for this companion and its verification receipt. [Page 35](Extended_Duration_Fields_Preprint_v2.pdf#page=35) gives the authorship, funding and competing-interest declarations.
