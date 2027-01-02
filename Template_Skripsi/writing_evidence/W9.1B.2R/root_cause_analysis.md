# Root Cause Analysis

## BibTeX parsing

The historical parser located fields with a line-oriented regular expression and ended a field at the next apparent field assignment or end of the entry block. Because entry boundaries and comments were not parsed structurally, trailing comments and the next entry could be included in values. DOI URL construction then quoted the contaminated value. Balanced-brace parsing in `W9_1B2R_recovery.py` prevents this failure while retaining the original field content separately.

## Citation extraction

The historical extractor scanned one physical line, created one row for each key in a command, and truncated the line to 500 characters. This conflated command occurrences, key mappings, and claims. The corrected utility records command-level occurrences, sentence context, grouped keys, and separate claim-source mappings.

## Classification

The W9.1B.2 classifier used a keyword list; words such as `kinematik` and `nonholonomik` triggered `SOURCE_DERIVED_EQUATION` even in narrative prose. The corrected classifier requires equation syntax for equation attribution and keeps narrative claims separate.

## Open full text

W9.1B.1 recorded three open URLs, but W9.1B.2 deliberately performed no content retrieval. The discrepancy is therefore an incomplete retrieval workflow, not a confirmed access failure.
