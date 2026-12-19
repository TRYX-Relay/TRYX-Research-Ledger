# One Tension

Earlier edition. See [Extended Duration Fields](../extended-duration-fields/) for the current preprint, MATHIC v1.9 and YM6b.

**Recursive Field Persistence and the Geometry of the Mass Gap**  
Virgil Lee Gattenby · TRYX / ENIAD · Yang–Mills Mathic v1.5 · 18 December 2026

[Read the three-page paper](One_Tension.pdf) · [Explore the complete Mathic](TRYX_Yang_Mills_Mathic_v1_5.md) · [All public papers](../README.md)

What does it cost to shift an entire state while neighboring amplitudes can cancel? On one open SU(2) square the magnetic difference sum stays fixed. The electric term yields a lower bound on each ordered spectral spacing. The paper derives that bound and compares three finite systems. The interacting four-dimensional continuum mass gap remains open in this work.

| Material | Contents |
|---|---|
| [One Tension · PDF](One_Tension.pdf) | Main result, proof and finite examples |
| [Mathic](TRYX_Yang_Mills_Mathic_v1_5.md) | Nine stages, 25 formula lyrics, sources and formal scope |
| [Python replay](TRYX_Yang_Mills_Mathic_v1_5.py) | Standalone computational checks with embedded C++17 |
| [Lean source](TRYX_Yang_Mills_v1_5.lean) | Fourteen declarations using Lean Std |
| [Verification receipt](TRYX_Yang_Mills_Receipt_v1_5.json) | Executed checks, exact results and axiom reports |

## Reproduce the calculations

Download the files above to one directory or use the following commands with Git, Python 3.9+, a C++17 compiler named `c++` and Lean 4.34.0-rc2. The [toolchain file](lean-toolchain) selects that release for elan users.

```sh
git clone https://github.com/TRYX-Relay/TRYX-Research-Ledger.git
cd TRYX-Research-Ledger/one-tension
python3 -B TRYX_Yang_Mills_Mathic_v1_5.py --verify > local-receipt.json
```

For the mathematical score alone use `--lyrics`. Omit flags to run the computational checks without Lean. With `--verify`, the program checks the score, compiles the Lean source with warnings treated as errors and checks the axiom reports. Compiler platform details can differ across systems.

The verification record distinguishes finite calculations from the analytic arguments in the paper. See §5.7 for the trial states and §6 for the scope of each research claim. The public edition keeps the original internal record identifiers as references and omits restricted archive links. All inputs required by the replay are included here.
