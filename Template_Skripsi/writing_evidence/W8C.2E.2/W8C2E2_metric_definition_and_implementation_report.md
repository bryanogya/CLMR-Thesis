# Metric Definition and Implementation Report

The former implementation used `cv2.norm(detected, projected, cv2.NORM_L2) / len(projected)` per image and then averaged those values. This is a normalized per-image L2 convention, not the conventional pointwise MRE.

The corrected implementation calculates every two-dimensional residual, its Euclidean magnitude, a global point-weighted MRE, a global RMSE, and the legacy value for comparison. It validates nonempty inputs, dimensions, matching point counts, finite coordinates, and finite outputs.

`calibrate()` now names the first OpenCV return value `opencv_rms`, validates its numerical value and outputs, and does not interpret it as a boolean. `run_calibration()` records it separately.

The historical metadata field `mean_reprojection_error` is retained as the legacy metric for backward compatibility. New future-run fields are `mean_reprojection_error_px`, `rmse_reprojection_error_px`, `opencv_rms_reprojection_error_px`, `valid_image_count`, `total_point_count`, `points_per_image`, `reprojection_error_definition`, and `metric_schema_version`.
