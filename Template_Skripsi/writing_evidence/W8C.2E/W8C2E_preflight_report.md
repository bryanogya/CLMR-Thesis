# W8C.2E Preflight Report

- Branch: `writing/w8c`
- Baseline commit: `22fedbf91e85582d52fa09b6e6ade6e56c069ad7`
- Existing W8C/W8C.1/W8C.2A-D changes were preserved.
- Pre-existing deletion of `W8B.1-R.zip` was not touched.
- Byte-identical backups were created for `bab1.tex`, `bab2.tex`, `bab3.tex`, and `bab4.md` before the W8C.2E edit.
- The only manuscript edit is a qualification of an unmeasured computational-burden comparison in `bab2.tex`.
- No simulation, PyBullet client, statistical rerun, hardware experiment, or LaTeX compilation was performed.

The MRE equation remains unchanged because the manuscript prose describes a mean Euclidean reprojection error while the displayed equation uses a squared norm and does not specify the denominator over image points. This requires user decision rather than silent normalization.
