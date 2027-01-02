# W9.1B.2R Audit Recovery Report

Status: **W9_1B2R_COMPLETE_WITH_DOCUMENTED_LIMITATIONS**

The corrected utility re-parsed 136 bibliography entries, extracted 92 citation commands with 99 key mappings, and produced 90 sentence-level atomic claim units. Historical W9.1A/W9.1B.1/W9.1B.2 evidence was preserved.

## Confirmed defects

1. The W9.1A parser used regex field boundaries and allowed comments or subsequent entry text to enter values.
2. The W9.1A citation inventory treated every key in a citation command as a separate occurrence and stored a fixed 500-character fragment.
3. W9.1B.2 classified broad technical keywords as equations, misclassifying narrative claims.
4. W9.1B.1 identified open URLs, but W9.1B.2 did not inspect their content; this was an incomplete retrieval attempt, not proof of access failure.

The source bibliography itself is not uniformly malformed. `Alwan2024` and `Azizi2021` are clean in the authoritative `.bib`; their historical inventory fields were contaminated by parser boundaries. `DeLuca1998` contains an actually duplicated/concatenated title in the source entry and is flagged for bibliographic correction review rather than silently altered.

## Counts and limitations

- Previous atomic claims: 99 occurrence-based units.
- Corrected atomic claims: 90 sentence-level units.
- Corrected claim-source mappings: 99.
- Historical verification outcomes requiring reassessment: 16.
- Regression tests: passed.

The corrected inventory improves traceability but does not complete substantive source-content verification.
