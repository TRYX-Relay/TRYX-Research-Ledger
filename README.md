# Extended Duration Fields — One Tension v1.9 — Palomar submission successor

Virgil Lee Gattenby · Original publication and verification: December 18, 2026.

This submission branch preserves the 34 original Lean proof declarations in
Solution.lean. The seven selected statements are the finite signed-amplitude
shift, the infinite-sequence cutting inequality, variational certificate spacing,
level spacing, first gap, matching certificate identification and the
single-square coefficient specialization. The Challenge states these and the
supporting definitions. The original public source is pinned at
[9f721d976cbe1a952d2b5dcc83b0b4daa154dd7a](https://github.com/TRYX-Relay/TRYX-Research-Ledger/blob/9f721d976cbe1a952d2b5dcc83b0b4daa154dd7a/extended-duration-fields/One_Tension_v1_9/One_Tension_v1_9.lean).
The original receipt and preprint v2 are included unchanged. The date of the
source proof remains December 18. This is a toolchain and packaging successor.

## Mathematical statement

For complex half-line sequences with summable squared norm, weighted electric
term and difference term, define the form with coefficients d,t; the
Casimir weight is n(n+2). The level is the supremum of lower bounds obtained
by annihilating j linear tests. When d,t are nonnegative, the level at j+k is
at least the level at j plus d k(k+2). For d positive, the first two levels
are separated by at least 3d. Matching lower and upper variational certificates
identify the level. The proof uses finite-codimension linear tests, tail
restriction, the preserved boundary term, and positivity of mass.

The paper supplies the analytic Hamiltonian identification and physical
interpretation; these Lean statements do not construct the interacting
four-dimensional Yang–Mills continuum or prove its physical mass gap. The
original receipt's 34 declarations passed under Lean 4.34.0-rc2. That historical
receipt does not certify this port to Lean 4.37.0; fresh full preflight is required.
No novelty, peer review, or registration is claimed.

## Reproduction

Use the pinned toolchain and manifest. Run `lake build`; then run the full
Palomar workflow on this exact commit. Challenge placeholders are intentional;
Solution contains no placeholder. The original publication main branch is
unchanged.

## License

[CC BY-NC 4.0](LICENSE) applies within the scope stated in [RIGHTS_AND_ATTRIBUTION.md](RIGHTS_AND_ATTRIBUTION.md), including the author-approved extension to this submission's Lean source and associated files only. Third-party dependencies retain their own licenses.
