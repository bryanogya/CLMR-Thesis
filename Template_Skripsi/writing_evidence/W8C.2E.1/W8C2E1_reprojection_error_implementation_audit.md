# Reprojection Error Implementation Audit

## Authoritative implementation

The implementation was found at `E:\Kuliah\SMT 8\SKRIPSI\REAL\camera_calibration.py`.

- `calibrate`, lines 58–62: calls `cv2.calibrateCamera(objpoints, imgpoints, img_shape, None, None)` and receives `ret`.
- `evaluate_calibration`, lines 65–73: manually projects each valid image with `cv2.projectPoints()`.
- Lines 68–69: `imgpoints2, _ = cv2.projectPoints(...)` followed by `error = cv2.norm(imgpoints[i], imgpoints2, cv2.NORM_L2) / len(imgpoints2)`.
- Lines 70–71: sums the per-image values and divides by `len(objpoints)`.
- Line 72: labels the result “Mean reprojection error” and reports pixels.
- `save_calibration`, lines 81–87: stores the manual value under `mean_reprojection_error` in `calibration_meta.json`.

## Mathematical equivalent

Let (M) be the number of valid calibration images and (n_i) the number of detected points in image (i). The implemented quantity is

\[
E_{\mathrm{impl}}=\frac{1}{M}\sum_{i=1}^{M}\frac{\left\|\mathbf p_i-\hat{\mathbf p}_i\right\|_2}{n_i}.
\]

It is a mean of per-image L2 norms normalized by the number of points in each image. Its unit is pixels. It is not the global RMS value `ret` returned by `cv2.calibrateCamera()`, and it is not the mean squared error.

## Manuscript correction

The previous equation incorrectly displayed a squared norm with an unspecified point denominator while the implementation computes a normalized L2 norm per image. Chapters II and III were corrected to describe the implementation-specific MRE and its pixel unit. No calibration script was executed and no calibration result was fabricated.

The saved metadata contains `mean_reprojection_error = 0.042771715916207355`; this value is reported only as an existing artifact value, not recomputed in this phase.
