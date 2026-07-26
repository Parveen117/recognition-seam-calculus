# Release audit for v0.1.0

## Verdict

The repository is technically ready for controlled public inspection, subject
to the post-visibility GitHub Actions verification described below. The released
scope is finite, deterministic, paper-facing, and separated from the private
research programme.

This audit is a mathematical, code, security-scope, and metadata review. It is
not a legal opinion. The author and repository owner has instructed that the
bounded companion repository be prepared for public release.

Pull request 1 was squash-merged into `main` as commit
`3cdd4c98251dd2f5fe43faa70eccc0d5c31b47b4`.

## Audited scope

The audit covers the Python package, tests, notebook, deterministic release
script, frozen JSON evidence, SHA-256 manifest, paper mapping, licence, patent
notice, and release documentation in pull request 1.

No private repository export, patent specification, device design, laboratory
mapping, credential, API token, local absolute path, RH package, or unpublished
continuum dataset is included in the release scope.

## Mathematical and code findings

### Nonlinear phase-seam holonomy

Exact rational arithmetic verifies local closure for `a`, `b`, `a_inverse`, and
`b_inverse`. The visible torus coordinates return to their initial values while
the integer memory coordinate changes by one. The endpoint-return ledger is
zero, so the released holonomy is exactly `(0,0,1)`.

### Target-blind transport

The finite matrices satisfy exact recognition intertwining. The induced quotient
maps have repair ranks `2 -> 1 -> 2`, with loss and birth values matching the
kernel-cokernel dimension ledger. The repair index is additive under composition.

### Ordered-product invariant calibration

The released `45 x 50` collapse map is explicitly identified as canonical rank
normal form. The module does not claim to reconstruct an unpublished full
coordinate matrix. It certifies formal dimension `50`, collapsed rank `45`,
blind dimension `5`, the exact displayed split-occurrence restriction matrix,
determinant `-2592`, and canonical repaired rank `50`.

### Generated-ledger admissibility

The admissible ledger is declared before observation, uses separated calibration
and evaluation identifiers, and carries declared composition and covariance
rules. A post-hoc cancellation ledger is rejected. Additive path composition and
inverse consistency are exact. The constitutive rectangle example is reported as
`24*log(3)`, preserving the visible factors of the formula.

### Compatibility projection

The released rational matrix is exactly idempotent. The raw pairing is `15/4`
and the projected compatible pairing is `-1/4`. The module states explicitly
that it is a self-contained finite witness, not publication of private continuum
calculations.

## Validation record

- Windows Python 3.11 local installation: PASS.
- Automated test suite: `6 passed`.
- Release evidence regeneration: PASS.
- Byte-identical deterministic output and clean Git diff: PASS.
- Independent isolated Python 3.13 execution of the released test logic: `6 passed`.
- Python 3.10, 3.11, and 3.12 syntax parsing of package, scripts, and tests: PASS.
- Frozen release contains five evidence files plus a SHA-256 manifest.

## GitHub Actions infrastructure note

The committed workflow targets Python 3.10, 3.11, and 3.12. While the repository
was private, every hosted-runner job failed before executing its first step and
GitHub exposed no job log. This is an account/runner-level infrastructure state,
not a test failure. The workflow must be rerun immediately after public
visibility is enabled. A failing post-public run reopens the release gate.

## Licence and rights boundary

Included material is distributed under BSD-3-Clause. The licence contains no
express patent grant. `PATENT_NOTICE.md` states that public visibility and the
repository licence grant no rights in excluded private research, unpublished
embodiments, patent claims, device architecture, or laboratory mappings.

## Remaining publication sequence

1. Run a fresh local clone validation from `main`.
2. Create and push annotated tag `v0.1.0` at the validated `main` commit.
3. Change repository visibility to public.
4. Rerun the GitHub Actions workflow and require all matrix jobs to pass.
5. Add the arXiv identifier and archival DOI later when assigned, without
   changing the frozen v0.1.0 evidence hashes.

Zenodo is optional and is not a prerequisite for initial public visibility.
