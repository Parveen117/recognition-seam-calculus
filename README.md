# Recognition-Seam Calculus

Computational companion to:

**Recognition-Seam Calculus Without an External Clock: Transition Differentials,
Composition Residues, and Stable Repair**

Author: Monty Dabas  
ORCID: 0009-0005-6948-209X

## Purpose

This repository contains deterministic, machine-verifiable finite examples used
in the Recognition-Seam Calculus paper. It is a reproducibility companion, not a
second foundational manuscript and not a public mirror of the private research
programme.

The first release candidate reproduces:

1. nonlinear phase-seam memory holonomy on `T^2 x Z`;
2. target-blind birth and loss under quotient transport;
3. the exact degree-five `50/45/5` ordered-product calibration;
4. generated-ledger admissibility and prior-declaration checks;
5. a self-contained compatibility projection whose pairing changes from
   `15/4` to `-1/4`.

## Exact headline results

```text
PHASE RETURN                         true
MEMORY HOLONOMY                      (0,0,1)
TARGET-BLIND REPAIR RANKS            2 -> 1 -> 2
ORDERED-PRODUCT DIMENSIONS           50 / 45 / 5
SPLIT-OCCURRENCE DETERMINANT         -2592
REPAIRED OBSERVATION RANK            50
RAW / COMPATIBLE PAIRING             15/4 -> -1/4
RETROSPECTIVE LEDGER CANCELLATION    rejected
```

## Install and test

From the repository root:

```bash
python -m pip install --upgrade pip
python -m pip install -e . pytest
python -m pytest -q
```

Generate deterministic machine-readable evidence:

```bash
python scripts/generate_release.py --output release/v0.1.0-rc1
```

Open the notebook:

```bash
jupyter notebook notebooks/rsc_reproducibility.ipynb
```

## Repository map

```text
src/rsc_examples/       exact finite example implementations
scripts/                deterministic release generator
notebooks/              notebook-first reproduction
release/v0.1.0-rc1/     frozen JSON evidence and SHA-256 manifest
tests/                  automated theorem-calibration checks
docs/                   paper mapping, claim scope and release gates
```

See [`docs/PAPER_MAPPING.md`](docs/PAPER_MAPPING.md) for the exact paper-to-code
mapping and [`docs/PUBLIC_RELEASE_CHECKLIST.md`](docs/PUBLIC_RELEASE_CHECKLIST.md)
for the gates that must close before public visibility.

## Licence

The included software, notebooks, tests, documentation, and machine-readable
examples are distributed under the **BSD 3-Clause License**. See [`LICENSE`](LICENSE).

The licence grants copyright permissions for material actually included in this
repository. It contains no express patent grant and grants no rights in excluded
private research material. See [`PATENT_NOTICE.md`](PATENT_NOTICE.md) for the
patent and research-rights boundary.

## Claim boundary

This repository does not include private MP, EMK, UGD, patent, device,
laboratory, RH, or proprietary calibration material. It does not prove an open
conjecture, establish a new physical law, or promote finite computation into a
continuum theorem.

The compatibility sign-reversal module is a self-contained finite algebraic
witness. It demonstrates why a raw channel packet may be misleading before
lawful compatibility projection; it does not publish private continuum data.

## Status

Private release candidate under construction. Public release requires passing
CI, independent proof/code review, legal and intellectual-property review, and
insertion of the final paper and archive metadata.
