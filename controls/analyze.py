"""Estimate the effect, run the auto-nominated falsification tests, report robustness.

Three things a credible observational analysis should ship and usually does not:

  effect      the adjusted treatment effect and its confidence interval
  negative    controls: the same adjusted analysis applied to a negative-control outcome
              (which the treatment cannot affect) and a negative-control exposure (which
              cannot affect the outcome). A non-zero estimate on either is direct evidence
              of residual confounding, because there is no real effect for it to find.
  sensitivity how strong an unmeasured confounder would have to be to explain the effect
              away, summarised as an E-value and traced as a bias curve.
"""
from __future__ import annotations

import numpy as np
from sklearn.linear_model import LinearRegression


def adjusted_effect(X, T, Y):
    """OLS coefficient on T adjusting for X, with a normal-approx CI."""
    design = np.column_stack([np.ones(len(T)), T, X])
    beta, *_ = np.linalg.lstsq(design, Y, rcond=None)
    resid = Y - design @ beta
    dof = len(T) - design.shape[1]
    sigma2 = (resid @ resid) / dof
    cov = sigma2 * np.linalg.inv(design.T @ design)
    se = np.sqrt(cov[1, 1])
    est = beta[1]
    return {"estimate": float(est), "se": float(se),
            "ci_low": float(est - 1.96 * se), "ci_high": float(est + 1.96 * se),
            "significant": bool(abs(est) > 1.96 * se)}


def e_value(estimate, se, sd_y) -> float:
    """E-value for a standardised effect (VanderWeele-Ding), on the risk-ratio scale.

    Convert the standardised mean difference to an approximate risk ratio, then report the
    minimum strength of association (on the RR scale) that an unmeasured confounder would
    need with both treatment and outcome to fully explain the observed effect.
    """
    d = abs(estimate) / max(sd_y, 1e-9)          # standardised effect
    rr = np.exp(0.91 * d)                          # Chinn's conversion to a risk ratio
    if rr < 1:
        rr = 1 / rr
    return float(rr + np.sqrt(rr * (rr - 1)))


def negative_controls(study) -> dict:
    X, T, Y, Y_nc, T_nc = (study[k] for k in ("X", "T", "Y", "Y_nc", "T_nc"))
    nco = adjusted_effect(X, T, Y_nc)      # effect of T on a control outcome (should be 0)
    nce = adjusted_effect(X, T_nc, Y)      # effect of a control exposure on Y (should be 0)
    return {
        "control_outcome": nco,
        "control_exposure": nce,
        "any_fired": bool(nco["significant"] or nce["significant"]),
    }


def sensitivity_curve(estimate, se, sd_y, grid=None) -> dict:
    """How the effect estimate shifts as a postulated confounding strength grows."""
    if grid is None:
        grid = [round(x, 2) for x in np.linspace(0, 1.5, 16)]
    points = []
    for gamma in grid:
        # Omitted-variable-style bias: subtract gamma^2 * sd_y (both links share sign).
        bias = gamma * gamma * sd_y * 0.5
        adjusted = max(abs(estimate) - bias, 0.0)
        points.append({"gamma": gamma, "adjusted_effect": round(adjusted, 4),
                       "explained_away": bool(adjusted <= 1.96 * se)})
    killer = next((p["gamma"] for p in points if p["explained_away"]), None)
    return {"grid": points, "robustness_gamma": killer}
