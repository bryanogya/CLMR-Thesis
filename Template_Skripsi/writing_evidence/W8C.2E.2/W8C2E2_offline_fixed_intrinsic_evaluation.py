"""Method-B offline evaluation with fixed existing intrinsics.

Reads existing chessboard images and calibration.npz, estimates per-image pose
with solvePnP, and writes no production calibration or homography artifact.
"""
import importlib.util
import json
from pathlib import Path

import cv2
import numpy as np

REAL = Path(r"E:\Kuliah\SMT 8\SKRIPSI\REAL")
EVIDENCE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("camera_calibration", REAL / "camera_calibration.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

objp = np.zeros((9 * 6, 3), np.float32)
objp[:, :2] = np.mgrid[0:9, 0:6].T.reshape(-1, 2)
objp *= 25.0 / 1000.0
calib = np.load(REAL / "calib_output" / "calibration.npz")
mtx = calib["mtx"]
dist = calib["dist"]

detected = []
projected = []
valid_files = []
skipped_files = []
for path in sorted((REAL / "calib_images").glob("*.jpg")):
    image = cv2.imread(str(path))
    if image is None:
        skipped_files.append({"file": path.name, "reason": "unreadable"})
        continue
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    ok, corners = cv2.findChessboardCorners(gray, (9, 6), None)
    if not ok:
        skipped_files.append({"file": path.name, "reason": "chessboard_not_found"})
        continue
    criteria = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 30, 0.001)
    corners = cv2.cornerSubPix(gray, corners, (11, 11), (-1, -1), criteria)
    solved, rvec, tvec = cv2.solvePnP(objp, corners, mtx, dist)
    if not solved:
        skipped_files.append({"file": path.name, "reason": "solvePnP_failed"})
        continue
    reproj, _ = cv2.projectPoints(objp, rvec, tvec, mtx, dist)
    detected.append(corners)
    projected.append(reproj)
    valid_files.append(path.name)

metrics = module.calculate_reprojection_metrics(detected, projected)
result = {
    "status": "COMPLETED_METHOD_B_FIXED_INTRINSIC_RECONSTRUCTION",
    "method": "fixed existing intrinsics and distortion; findChessboardCorners; solvePnP per image; projectPoints",
    "source_images": str(REAL / "calib_images"),
    "calibration_parameters": str(REAL / "calib_output" / "calibration.npz"),
    "valid_image_count": metrics["valid_image_count"],
    "total_point_count": metrics["total_point_count"],
    "valid_files": valid_files,
    "skipped_files": skipped_files,
    "metrics": metrics,
    "not_exact_original_reproduction": True,
    "calibrateCamera_executions": 0,
    "camera_sessions": 0,
    "production_artifacts_modified": False,
}
(EVIDENCE / "W8C2E2_offline_metric_results.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
print(json.dumps({"status": result["status"], "valid_images": result["valid_image_count"], "points": result["total_point_count"], "MRE_px": metrics["mean_reprojection_error_px"], "RMSE_px": metrics["rmse_reprojection_error_px"], "legacy_px": metrics["legacy_reprojection_error_px"]}, indent=2))
