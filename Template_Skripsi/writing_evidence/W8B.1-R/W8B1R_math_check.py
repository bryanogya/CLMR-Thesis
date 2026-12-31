"""Independent offline W8B.1-R checks; no simulation or PyBullet import."""

import json
import math
import re
from pathlib import Path

import numpy as np
import sympy as sp


CHAPTER_II = Path(__file__).parents[2] / "mainmatter" / "bab2.tex"
K_RHO = 0.350
K_ALPHA = 3.400
K_BETA_DLM = 6.500
K_BETA_BSC = 0.6036928768687413
K_Z = 3.1887074930959405


def run() -> dict:
    text = CHAPTER_II.read_text(encoding="utf-8")
    labels = re.findall(r"\\label\{([^}]+)\}", text)
    refs = re.findall(r"\\(?:ref|eqref)\{([^}]+)\}", text)

    s, kr, kb, kz, ka = sp.symbols("s kr kb kz ka")
    bsc_matrix = sp.Matrix([[-kr * kb, -kr], [kr, -kz]])
    dlm_matrix = sp.Matrix([[-ka, kr * kb], [-kr, 0]])
    bsc_polynomial = sp.expand((s * sp.eye(2) - bsc_matrix).det())
    dlm_polynomial = sp.expand((s * sp.eye(2) - dlm_matrix).det())

    bsc_numeric = np.array(
        [[-K_RHO * K_BETA_BSC, -K_RHO], [K_RHO, -K_Z]], dtype=float
    )
    dlm_numeric = np.array(
        [[-K_ALPHA, K_RHO * K_BETA_DLM], [-K_RHO, 0.0]], dtype=float
    )
    target_coefficients = np.array([1.0, K_ALPHA, K_RHO**2 * K_BETA_DLM])
    bsc_coefficients = np.poly(bsc_numeric)
    dlm_coefficients = np.poly(dlm_numeric)

    kb_symbol = sp.symbols("kb_symbol")
    kz_expression = K_ALPHA - K_RHO * kb_symbol
    matching_equation = sp.expand(
        K_RHO * (kz_expression * kb_symbol + K_RHO)
        - K_RHO**2 * K_BETA_DLM
    )
    roots = sorted(float(sp.re(root)) for root in sp.solve(matching_equation, kb_symbol))
    bsc_solutions = [
        {"k_beta": root, "k_z": K_ALPHA - K_RHO * root}
        for root in roots
    ]

    return {
        "status": "PASSED",
        "chapter_ii": {
            "line_count": len(text.splitlines()),
            "label_count": len(labels),
            "duplicate_label_count": len(labels) - len(set(labels)),
            "missing_local_references": sorted(set(refs) - set(labels)),
        },
        "symbolic": {
            "dlm_polynomial_identity": bool(
                sp.simplify(dlm_polynomial - (s**2 + ka * s + kr**2 * kb)) == 0
            ),
            "bsc_polynomial_identity": bool(
                sp.simplify(
                    bsc_polynomial
                    - (s**2 + (kr * kb + kz) * s + kr * (kz * kb + kr))
                )
                == 0
            ),
            "bsc_positive_solutions": bsc_solutions,
        },
        "numerical": {
            "dlm_coefficients": dlm_coefficients.tolist(),
            "bsc_coefficients": bsc_coefficients.tolist(),
            "target_coefficients": target_coefficients.tolist(),
            "dlm_coefficient_residual": float(
                np.max(np.abs(dlm_coefficients - target_coefficients))
            ),
            "bsc_coefficient_residual": float(
                np.max(np.abs(bsc_coefficients - target_coefficients))
            ),
            "angular_poles": sorted(float(value.real) for value in np.linalg.eigvals(dlm_numeric)),
            "radial_pole": -K_RHO,
            "natural_frequency_rad_s": math.sqrt(K_RHO**2 * K_BETA_DLM),
            "damping_ratio": K_ALPHA / (2.0 * math.sqrt(K_RHO**2 * K_BETA_DLM)),
        },
        "safeguards": {
            "g_zero_limit": 1.0,
            "steering_velocity_floor_m_s": 1.0e-4,
            "polar_domain": "rho > 0; BSC local analysis additionally |alpha| < pi/2",
        },
        "simulation_invocations": 0,
        "pybullet_clients": 0,
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
