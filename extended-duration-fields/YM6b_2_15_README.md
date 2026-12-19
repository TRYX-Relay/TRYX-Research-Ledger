# YM6b 2.15 · Extended Duration Fields
Public review edition · 18 December 2026

Download [YM6b 2.15](https://github.com/TRYX-Relay/TRYX-Research-Ledger/raw/refs/heads/main/extended-duration-fields/YM6b_2_15.html) and open the saved HTML in a desktop browser. It runs locally and includes the preprint, stereo stimulus, Python runner and verification record. The earlier research panel is excluded.

## Start with a forecast

1. Open Forecast lab and select Light, Sound or Mirror. Freeze the settings and save the forecast before revealing the result.
2. Run the trials. Save the full JSON before changing inputs. Large runs can produce large files. For Light and Sound the first trial shows the three withheld means. Each trial retains block readings, individual predictions, contrast, intervals and decisions. Percentiles summarize mean contrast or mirror delay.
3. Change one condition at a time. Keep the seed fixed for a matched comparison or use Next seed for another noise sequence. Try a phase error or mirror drift to see how the controls respond.

The normalized simulation assumes additive Gaussian noise. For each light or sound configuration a separate pseudorandom stream generates 199 null trials with matching noise and block count. The larger of the maximum null mean contrast and the manual minimum becomes the floor. A new exchangeable continuous null score exceeds the calibration maximum with probability 1/200 under the model. That figure is neither a guarantee for a particular frozen calibration nor a physical error rate. Mirror uses an illustrative timing rule and separate stationary control.

## Use your own data

**Recordings → Light or Sound.** Paste comma-separated rows without headers. Each phase row contains block ID, angle in degrees, background, raw solo A, raw solo B and raw joint power. Use linear units. Use the same background convention throughout. The app subtracts background once from each power. For example, 1,0,1,2,2,5 gives a signed reading of 1. Use positive integer block IDs in acquisition order. Supply all three even angles in each block first. Use 10, 20, 30, 50, 100 or 200 independent blocks.

Supply at least ten independent noise blocks from matched calibration. Each row contains six normalized noise values in ascending phase order. The recording screen uses the largest individual null contrast, a conservative operational choice distinct from the Monte Carlo rule. Supply the solo floor and five tolerances before freezing. Save the plan. Reveal 60°, 180° and 300° by ID. Record the blocked-slit or shuffled-repeat outcome and supporting notes. The tool relies on the operator for those controls and for true independence. The exchange test swaps 60° and 180° in a copy. If the readings coincide the exchange may be unresolved. Inspect the signed sums and keep a follow-up run for any repeatability claim.

**Sound.** Download the original stimulus from Recordings → Sound. The digital check sums the channels. For live sessions load one aligned 25-second mono recording per block in 48 kHz 16-bit PCM WAV format. Use unique filenames and enter the playback order of the six phases for each batch. The analyzer uses the central second of each tone and estimates background from the first and last seconds. Retain the source audio and original settings independently. The form masks odd powers until freeze. For independent blinding use a separate custodian and split CSV files.

**Mirror.** Enter at least three increasing one-way distances with paired arrival and reference readings in ns. Align reverse readings by distance. Both fits use a free intercept. A resolution check compares the predicted travel change, the stationary drift and the two slopes. It is a diagnostic, not a formal hypothesis test.

**Save before switching.** Changing recording type clears that form. Closing the browser clears unsaved runs. Numerical input files stay local.

## Checks and provenance

Paper runs nine worked examples. D1–D7 runs browser challenges. For the full v1.9 computation, download the existing Python engine from Native tools and run `python3 YM6b_2_15.py check` with Python 3.9+ and a C++17 compiler. The nine stages link to all 14 numbered results in the paper. The runner includes the v1.9 stage calculations and reference JSON. For a new Lean build use the [standalone score](One_Tension_v1_9/One_Tension_Mathic_v1_9.md).

Calibration adapts the paired recovery calculation from Candle 07, the late-minus-early comparison from Witness 06 and interpolated first crossing from Clock 05. It includes their original Python reports recalculated from saved readings. These are separate finite experiments. No new lattice trajectories were generated.

## Verification record

The embedded PDF, WAV and Python runner matched their source bytes. Browser tests displayed 9/9 worked examples and 7/7 controls. Tests exercised Table 4, the digital stereo sum, synthetic mono PCM, invalid phase orders, absent and duplicated phases, a missing solo path and unequal mirror spacing.

Zero-visibility stress test with 200 blocks per trial, noise σ 0.5, tolerance 0.30 and requested floor 0.20. Each cell shows trials classified Inside out of 100.

| Seed | Light | Sound |
|---|---:|---:|
| 261218 | 0 | 0 |
| 261219 | 0 | 0 |
| 50565 | 0 | 1 |

The other 599 trials returned Low contrast. With the original seed, 2.13 had returned Inside for 98 light and 97 sound trials. All these results are simulated. No apparatus, interacting continuum mass gap or new formal proof was validated.
