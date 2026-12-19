# Extended Duration Fields · Final verification
18 December 2026 · Public review · Preprint v1 · MATHIC v1.9 · YM6b 2.15

**PASS within the declared scope.** The [paper](Extended_Duration_Fields_Preprint_v1.pdf) and the [v1.8 record cited on page 45](One_Tension_v1_8/One_Tension_Receipt_v1_8.json) are unchanged.

## What changed

The [v1.9 score](One_Tension_v1_9/One_Tension_Mathic_v1_9.md) puts the unit example first, maps the 14 numbered results to paper pages and executable stages, and gives the three experiment protocols separate from proof claims. The driver now takes its nine reference outputs from v1.8. All nine recomputed outputs equal those in the previous verified receipt, including all four preparation readings. The recorded T1 deviation is now zero because the comparison baseline advanced from v1.7 to v1.8.

## Evidence

| Check | Outcome |
|---|---|
| [Fresh Lean verification](One_Tension_v1_9/One_Tension_Receipt_v1_9.json) | Lean 4.34.0-rc2, warnings treated as errors. All 34 declarations passed. The source body and 34 axiom reports match v1.8. No new theorem is claimed. |
| Coverage | T2 has 2 declarations, T3 has 25, T4 has 1, T5 has 2 and T9 has 4. Dependencies remained within propext, Classical.choice and Quot.sound. |
| Score | All 29 cues and six campaign headings matched. The driver checked the 14-row map against its reference and the named output fields. A changed page number was rejected. This checks agreement, not the truth of the prose. |
| [Ordinary replay](One_Tension_v1_9/One_Tension_Replay_v1_9.json) | All nine stages replayed without invoking Lean. This record intentionally sets lean_rerun to false. |
| [Independent endpoint check](One_Tension_v1_9/Check_Endpoints.py) | Reverse exact elimination verified the counts at 20 endpoints across five couplings. At unit coupling and spacing the gap lies between 3.26909918549 and 3.26909918555. |
| [YM6b 2.15](YM6b_2_15.html) | The JavaScript harness reproduced the prior examples, controls, PCM tests and forecast log. In 600 simulated zero-visibility trials, one sound trial was classified inside and 599 returned low contrast. |
| Download and navigation | A simulated document exercised the stage renderer and download handlers. The 14 destinations matched the map. The exported receipt matched the verified JSON and the exported Python runner passed all nine stages. Chrome aborted at startup, so a live browser interaction and visual review of the new controls remain unverified. |

The formal argument establishes variational spacing under its stated assumptions. The paper supplies the Hamiltonian identification. Q1.a passes for the finite preparation. Q1.b through Q1.f remain unmet, including the interacting continuum mass gap. Simulation results do not substitute for laboratory measurements.

For reproduction follow the [README](README.md#replay-and-verification). The [operator guide](YM6b_2_15_README.md) explains the native runner and experimental controls. The public HTML excludes the historical panel.
