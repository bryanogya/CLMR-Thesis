# W9.1B.1 Verification Report

Status: **W9_1B1_COMPLETE_WITH_DOCUMENTED_LIMITATIONS**

## Scope and access

The audit covered all 67 unique citation keys from the W9.1A cited-key inventory. Crossref API access was available and selected priority records were checked against publisher or arXiv records. No manuscript, bibliography, simulation, or historical evidence file was modified.

## Outcomes

- Processed: 67/67 keys.
- Primary metadata statuses: {'VERIFIED_METADATA_MATCH': 48, 'UNVERIFIED_ACCESS_LIMITATION': 9, 'AMBIGUOUS_IDENTITY': 6, 'VERIFIED_METADATA_WITH_DISCREPANCIES': 2, 'PARTIALLY_VERIFIED': 2}.
- Full-text availability: {'FULL_TEXT_NOT_LOCATED': 64, 'OPEN_FULL_TEXT': 3}.
- Confirmed duplicate identities: none.
- Checkpoint: complete; no pending keys.

A `VERIFIED_METADATA_MATCH` status means that the available external metadata matched the local identity under the recorded comparison rule. It does not establish claim-to-source support. `OPEN_FULL_TEXT` is recorded only for the three named open records; a publisher or API landing page alone was not counted as full text.

## Priority entries

- `Wiech2019`: DOI and title/year/venue match an external Crossref/publisher record.
- `Han2024`: external record located; title contains a documented wording difference and the article is linked through arXiv.
- `Chaudhry2025`: external arXiv record is available; Crossref request was rate-limited during batch processing, so metadata remains limited to the recorded external identity evidence.
- `NOAAmagnetic`: not present among the 67 cited keys in the W9.1A Chapters I–III inventory; no correction is proposed in this cited-source audit.

## Limitations and handoff

Metadata identity verification is not full-text verification and does not establish that a source supports a manuscript claim. Sources with missing DOI, title-search ambiguity, HTTP failures, or year discrepancies remain explicitly classified in the CSV registers. W9.1B.2 should use this inventory for claim-to-source alignment, resolve remaining priority-source metadata from primary records where possible, and preserve the recorded uncertainty.
