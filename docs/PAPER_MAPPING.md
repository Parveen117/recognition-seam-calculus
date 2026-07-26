# Paper-to-code mapping

This repository reproduces finite calculations stated in version 0.7 of the
manuscript *Recognition-Seam Calculus Without an External Clock: Transition
Differentials, Composition Residues, and Stable Repair*.

The arXiv identifier will be inserted after assignment. The absence of that
identifier does not alter the frozen release hashes or the theorem-calibration
content.

| Paper object | Module | Machine-verifiable statement |
|---|---|---|
| Nonlinear phase-seam loop | `rsc_examples.holonomy` | Visible torus phases return while memory holonomy is `(0,0,1)`; every elementary arrow closes under its predeclared ledger. |
| Blind-mode merger and birth | `rsc_examples.blind_transport` | Repair ranks are `2 -> 1 -> 2`; loss and birth obey the exact kernel-cokernel ledger and the repair index is additive. |
| Degree-five ordered-product invariants | `rsc_examples.ordered_product` | In canonical rank coordinates, formal dimension `50`, collapsed rank `45`, blind dimension `5`, exact split restriction determinant `-2592`, and repaired rank `50`. |
| Generated-ledger admissibility | `rsc_examples.ledgers` | Prior declaration, calibration/evaluation separation, path composition and inverse consistency are checked; retrospective cancellation is rejected. |
| Compatibility sign reversal | `rsc_examples.compatibility_witness` | A complete raw packet has pairing `15/4`, while its exact compatible projection has pairing `-1/4`. |

The ordered-product module does not claim to reproduce an unpublished full
`45 x 50` coordinate matrix. It uses canonical rank normal form for the collapse
map and the exact split-occurrence restriction matrix stated in the paper.

The compatibility witness is deliberately self-contained. It demonstrates the
finite algebraic phenomenon and does not expose or certify private continuum
research calculations.
