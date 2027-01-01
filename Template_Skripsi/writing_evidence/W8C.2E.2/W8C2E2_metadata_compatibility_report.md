# Metadata Compatibility

The old `mean_reprojection_error` key is preserved and now explicitly represents the legacy normalized per-image L2 metric in future outputs. New keys distinguish pointwise MRE, RMSE, OpenCV RMS, image count, point count, points per image, definition, and schema version.

No existing production metadata was overwritten. The existing `calibration_meta.json` remains unchanged. The schema change applies only to future calls to `save_calibration()` and is versioned as `2.0`.
