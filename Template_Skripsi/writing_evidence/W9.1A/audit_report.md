# W9.1A Literature, Citation, and Bibliography Audit

## Scope and integrity

This audit inspected citation commands in `mainmatter/bab1.tex`, `bab2.tex`, and `bab3.tex`, and the active bibliography files `new_ref.bib` and `backmatter/mybib1.bib`. The proposed bibliography files in W8C and W8C.1 were treated as evidence queues, not production bibliography sources. No manuscript, bibliography, code, calibration artifact, or figure was modified.

`AGENTS.md`, repository-root `README.md`, and repository-root `PROGRESS.md` were not present in the recovery working root. The branch was `writing/w9c`; the pre-existing working tree was preserved.

## Inventory results

- Citation occurrences in Chapters I–III: **99**.
- Unique cited keys: **67**.
- Unresolved citation keys: **0**.
- Parsed bibliography entries: **136**.
- Unused entries relative to Chapters I–III: **69**.
- Possible duplicate title-year reference groups: **0**.
- Audited citation-linked claim occurrences: **99**.
- Full-text source verifications: **0**.

All 67 cited keys resolve to a local bibliography entry. This is citation-key integrity only; it is not evidence that the cited source supports the associated claim.

## Findings

`F-001` is HIGH: all 67 cited sources remain unverified at full-text/publisher level. The source alignment register therefore marks them `UNVERIFIED` rather than treating bibliography presence as scientific support.

`F-002` is MEDIUM: four entries have incomplete locally detectable required metadata: `Han2024`, `Chaudhry2025`, `Jaakko2012`, and `NOAAmagnetic`. Some omissions may be appropriate for a preprint, institutional item, or web/miscellaneous reference and require source-type review before correction.

`F-003` is MEDIUM/OPEN: no exact duplicate title-year groups were detected by the local normalization heuristic. This does not rule out duplicate works with variant titles or transliteration.

`F-004` is INFO: 69 bibliography entries are unused in Chapters I–III. They may be template or future-work entries; no deletion is recommended during audit.

## Verification limitation

This phase performed deterministic local parsing and alignment. It did not claim DOI, publisher, or full-text verification. The external-source verification queue is therefore handed to W9.1B.
