# Offline Evaluation Report

Method B was used because original detected points and per-image extrinsic vectors were not saved. Existing camera intrinsics and distortion coefficients were loaded from `calibration.npz`; existing chessboard images were processed offline with the existing corner-detection procedure; per-image poses were estimated with `solvePnP`; and points were reprojected with `projectPoints`.

Results from 50 valid images and 2,700 points:

- Corrected pointwise global MRE: **0.22642292156824415 px**.
- Corrected global RMSE: **0.6351692537533118 px**.
- Recalculated legacy metric: **0.04277139531449478 px**.
- Existing metadata legacy value: **0.042771715916207355 px**.

These are fixed-intrinsic offline reconstruction values, not an exact replay of the original calibration residuals, because original `rvecs`, `tvecs`, and detected-point arrays were unavailable. No intrinsic parameters were optimized and no production artifacts were changed.
