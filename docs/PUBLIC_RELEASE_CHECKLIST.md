# Public release checklist

The repository must remain private until every required item is closed.

## Mathematical and computational gates

- [x] Finite examples correspond to explicit statements in the paper.
- [x] Exact arithmetic is used where the published values are rational or integral.
- [x] Automated tests cover every released example.
- [x] Release JSON is generated deterministically.
- [x] SHA-256 hashes are recorded in a machine-readable manifest.
- [ ] Independent proof and code review completed.
- [ ] Paper version, arXiv identifier and final theorem numbering inserted.

## Security and intellectual-property gates

- [x] No credentials, tokens or local absolute paths are committed.
- [x] No private MP, EMK, UGD, patent, device, laboratory or RH files are included.
- [x] The compatibility witness is a self-contained finite example.
- [ ] Human legal/IP review completed.
- [x] BSD-3-Clause software and documentation licence selected and committed.
- [x] Patent and excluded-research boundary notice committed.

## Release gates

- [ ] GitHub Actions passes on all supported Python versions.
- [ ] Clean-checkout reproduction command passes.
- [ ] `v0.1.0` release tag created.
- [ ] Zenodo archive and DOI created, if used.
- [ ] Repository visibility changed to public only after all preceding checks.
