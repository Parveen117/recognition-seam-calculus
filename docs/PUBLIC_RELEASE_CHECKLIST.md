# Public release checklist

This checklist separates gates that must close before visibility changes from
verification that can only occur after GitHub public runners become available.

## Pre-publication mathematical and computational gates

- [x] Finite examples correspond to explicit statements in paper version 0.7.
- [x] Exact arithmetic is used where the released values are rational or integral.
- [x] Automated tests cover every released example.
- [x] Release JSON is generated deterministically.
- [x] SHA-256 hashes are recorded in a machine-readable manifest.
- [x] Second-pass mathematical and code audit completed and documented.
- [x] Ordered-product canonical-coordinate boundary stated explicitly.
- [x] Paper-to-code mapping identifies version 0.7; arXiv identifier is deferred until assignment.

## Pre-publication security and rights gates

- [x] No credentials, tokens, or local absolute paths are committed.
- [x] No private MP, EMK, UGD, patent, device, laboratory, RH, or continuum files are included.
- [x] Compatibility witness is a self-contained finite example.
- [x] Repository owner and author instructed preparation for bounded public release.
- [x] BSD-3-Clause software and documentation licence selected and committed.
- [x] Patent and excluded-research boundary notice committed.
- [x] Audit states explicitly that it is not a legal opinion.

## Pre-publication release gates

- [x] Windows Python 3.11 test suite passes: `6 passed`.
- [x] Deterministic regeneration leaves a clean Git diff.
- [x] Isolated Python 3.13 execution passes: `6 passed`.
- [x] Python 3.10, 3.11, and 3.12 syntax parsing passes.
- [x] Final package, citation, notebook, and evidence version set to `v0.1.0`.
- [x] Pull request 1 squash-merged into `main` as `3cdd4c98251dd2f5fe43faa70eccc0d5c31b47b4`.
- [ ] Fresh local clone of `main` passes tests and regeneration.
- [ ] Annotated tag `v0.1.0` created and pushed.
- [ ] Repository visibility changed to public.

## Mandatory post-visibility verification

- [ ] GitHub Actions passes on Python 3.10, 3.11, and 3.12.
- [ ] Public README, licence, citation metadata, and release manifest render correctly.
- [ ] Any failed public workflow immediately reopens the release gate.
- [ ] Zenodo DOI added later if archival registration is used.
- [ ] arXiv identifier added later when assigned.
