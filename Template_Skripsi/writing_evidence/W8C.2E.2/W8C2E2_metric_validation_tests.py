"""Offline synthetic tests for camera reprojection metrics.

This file never opens a camera, runs the calibration menu, or invokes
cv2.calibrateCamera().
"""
import importlib.util
import json
from pathlib import Path

import numpy as np


REAL_SCRIPT = Path(r"E:\Kuliah\SMT 8\SKRIPSI\REAL\camera_calibration.py")
EVIDENCE_DIR = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("camera_calibration", REAL_SCRIPT)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


def assert_close(actual, expected, name):
    if not np.isclose(actual, expected, rtol=1e-10, atol=1e-10):
        raise AssertionError(f"{name}: {actual} != {expected}")


def run():
    results = []

    zero = [np.zeros((4, 2))]
    results.append(("zero_residual", module.calculate_reprojection_metrics(zero, zero)))
    uniform = [np.zeros((4, 2))]
    uniform_projected = [np.array([[1, 0], [0, 1], [1, 0], [0, 1]], dtype=float)]
    results.append(("uniform_magnitude", module.calculate_reprojection_metrics(uniform, uniform_projected)))
    one_34 = [np.zeros((1, 2))]
    results.append(("two_dimensional_3_4", module.calculate_reprojection_metrics(one_34, [np.array([[3, 4.]])])) )
    nonuniform = [np.zeros((3, 2))]
    nonuniform_projected = [np.array([[0.2, 0], [0.4, 0], [0.9, 0]])]
    results.append(("nonuniform", module.calculate_reprojection_metrics(nonuniform, nonuniform_projected)))
    different_counts = module.calculate_reprojection_metrics(
        [np.zeros((1, 2)), np.zeros((3, 2))],
        [np.array([[1., 0]]), np.array([[0., 1], [1., 0], [0., -1]])],
    )
    results.append(("different_point_counts", different_counts))
    replicated = module.calculate_reprojection_metrics(
        [np.zeros((2, 2)), np.zeros((2, 2))],
        [np.ones((2, 2)), np.ones((2, 2))],
    )
    results.append(("replication", replicated))

    assert_close(results[0][1]["mean_reprojection_error_px"], 0, "zero MRE")
    assert_close(results[0][1]["rmse_reprojection_error_px"], 0, "zero RMSE")
    assert_close(results[1][1]["mean_reprojection_error_px"], 1, "uniform MRE")
    assert_close(results[1][1]["rmse_reprojection_error_px"], 1, "uniform RMSE")
    assert_close(results[1][1]["legacy_reprojection_error_px"], 0.5, "uniform legacy")
    assert_close(results[2][1]["mean_reprojection_error_px"], 5, "3-4 MRE")
    assert_close(results[2][1]["rmse_reprojection_error_px"], 5, "3-4 RMSE")
    assert_close(results[3][1]["mean_reprojection_error_px"], 0.5, "nonuniform MRE")
    assert_close(results[3][1]["rmse_reprojection_error_px"], np.sqrt(1.01 / 3), "nonuniform RMSE")
    if different_counts["total_point_count"] != 4:
        raise AssertionError("point-weighted total count failed")
    if not (replicated["mean_reprojection_error_px"] <= replicated["rmse_reprojection_error_px"]):
        raise AssertionError("MRE <= RMSE failed")

    invalid_cases = 0
    for detected, projected in (
        ([], []),
        ([np.zeros((1, 2))], [np.zeros((2, 2))]),
        ([np.array([[np.nan, 0]])], [np.zeros((1, 2))]),
        ([np.zeros((1, 3))], [np.zeros((1, 3))]),
    ):
        try:
            module.calculate_reprojection_metrics(detected, projected)
        except ValueError:
            invalid_cases += 1
    if invalid_cases != 4:
        raise AssertionError(f"invalid input coverage failed: {invalid_cases}")

    metadata_dir = EVIDENCE_DIR / "synthetic_metadata"
    metadata_dir.mkdir(exist_ok=True)
    module.save_calibration(np.eye(3), np.zeros((1, 5)), metadata_dir, results[3][1], opencv_rms=0.25)
    metadata = json.loads((metadata_dir / "calibration_meta.json").read_text())
    required = {
        "mean_reprojection_error_px", "rmse_reprojection_error_px",
        "opencv_rms_reprojection_error_px", "valid_image_count", "total_point_count",
        "points_per_image", "reprojection_error_definition", "metric_schema_version",
    }
    if not required.issubset(metadata):
        raise AssertionError("metadata schema is incomplete")
    if metadata["opencv_rms_reprojection_error_px"] != 0.25:
        raise AssertionError("OpenCV RMS metadata was not preserved")

    return {
        "status": "PASSED",
        "cases_passed": 10,
        "invalid_input_cases_passed": invalid_cases,
        "camera_sessions": 0,
        "calibration_executions": 0,
        "metadata_schema_test": "PASSED",
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
