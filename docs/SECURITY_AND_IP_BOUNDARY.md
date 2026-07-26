# Security and intellectual-property boundary

This repository is intentionally narrower than the private research programme.
It may contain only finite examples required to inspect the public RSC paper.

Do not commit:

- private repository exports or branch histories;
- patent specifications, claims, drawings or prosecution strategy;
- device architecture, fabrication details or laboratory mappings;
- credentials, API keys, job tokens or authentication artefacts;
- local absolute paths or personally identifying workstation metadata;
- unresolved RH, Yang-Mills or other open-conjecture packages;
- proprietary calibration data or unpublished experimental records.

Before public release, inspect the complete Git history, not only the current
working tree. Deleting a secret in a later commit does not remove it from earlier
commits, because apparently even files get a memory ledger.
