"""An observational study with measured confounders and an optional hidden one.

A causal claim from observational data lives entirely in its assumptions, and the most
important one, no unmeasured confounding, is untestable directly. But it leaves
fingerprints. This simulator builds a study where the truth is known: a treatment T with
a real effect on outcome Y, measured confounders X, negative-control variables that T
must not affect, and a switch for an unmeasured confounder U that biases everything. On
the clean world the negative controls should stay silent and the effect estimate should
be robust; on the confounded world the controls should fire and the robustness should
collapse. That contrast is what validates the service.
"""
from __future__ import annotations

import numpy as np

from .config import N, seed


def make_study(u_strength: float, true_effect: float, label: str):
    rng = np.random.default_rng(seed(f"study/{label}"))
    p = 4
    X = rng.normal(size=(N, p))                     # measured confounders
    U = rng.normal(size=N)                          # unmeasured confounder

    # Treatment depends on measured confounders and (if present) the hidden one.
    logit_t = X @ rng.normal(scale=0.6, size=p) + u_strength * U
    T = (rng.uniform(size=N) < 1 / (1 + np.exp(-logit_t))).astype(float)

    # Outcome: real treatment effect + measured confounding + hidden confounding.
    Y = true_effect * T + X @ rng.normal(scale=0.5, size=p) + u_strength * U + rng.normal(size=N)

    # Negative-control OUTCOME: T does NOT cause it, but it shares the confounders.
    Y_nc = X @ rng.normal(scale=0.5, size=p) + u_strength * U + rng.normal(size=N)

    # Negative-control EXPOSURE: does NOT cause Y, but shares the confounders with T.
    logit_tnc = X @ rng.normal(scale=0.6, size=p) + u_strength * U
    T_nc = (rng.uniform(size=N) < 1 / (1 + np.exp(-logit_tnc))).astype(float)

    return {
        "X": X, "T": T, "Y": Y, "Y_nc": Y_nc, "T_nc": T_nc,
        "true_effect": true_effect, "u_strength": u_strength,
    }
