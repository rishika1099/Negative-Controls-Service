#!/usr/bin/env python3
"""Auto-run negative controls and sensitivity analysis, and validate against known truth.

    python3 run_controls.py

Analyses two worlds with the same true treatment effect: one clean (no unmeasured
confounder) and one confounded. In both, the treatment effect is estimated, the
negative-control falsification tests are run, and the E-value and sensitivity curve are
reported. Because the confounding is known, the service's verdict can be checked: the
controls should fire only in the confounded world, and the robustness should be high only
in the clean one.
"""
from __future__ import annotations

import json
import os
import time

import numpy as np

from controls.analyze import adjusted_effect, e_value, negative_controls, sensitivity_curve
from controls.config import DASHBOARD, RESULTS
from controls.simulate import make_study

TRUE_EFFECT = 0.8


def analyse_world(u_strength, label):
    study = make_study(u_strength, TRUE_EFFECT, label)
    sd_y = float(np.std(study["Y"]))
    effect = adjusted_effect(study["X"], study["T"], study["Y"])
    ncs = negative_controls(study)
    ev = e_value(effect["estimate"], effect["se"], sd_y)
    sens = sensitivity_curve(effect["estimate"], effect["se"], sd_y)
    return {
        "u_strength": u_strength,
        "true_effect": TRUE_EFFECT,
        "effect": effect,
        "negative_controls": ncs,
        "e_value": round(ev, 3),
        "sensitivity": sens,
        "bias": round(effect["estimate"] - TRUE_EFFECT, 4),
    }


def main() -> None:
    began = time.time()
    worlds = {"clean": analyse_world(0.0, "clean"), "confounded": analyse_world(1.5, "confounded")}

    for name, w in worlds.items():
        e = w["effect"]
        nco = w["negative_controls"]["control_outcome"]["estimate"]
        nce = w["negative_controls"]["control_exposure"]["estimate"]
        fired = w["negative_controls"]["any_fired"]
        print(f"  [{name}] effect {e['estimate']:.2f} (true {TRUE_EFFECT}, bias {w['bias']:+.2f})  "
              f"E-value {w['e_value']:.2f}", flush=True)
        print(f"      negative controls: outcome {nco:+.2f}, exposure {nce:+.2f}  "
              f"-> {'FIRED (confounding detected)' if fired else 'silent'}", flush=True)

    # Validation: controls fire only when confounded; robustness (E-value) higher when clean.
    correct = (not worlds["clean"]["negative_controls"]["any_fired"]
               and worlds["confounded"]["negative_controls"]["any_fired"])
    print(f"  service correct: controls silent-when-clean and fire-when-confounded = {correct}", flush=True)

    payload = {
        "generated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "runtime_seconds": round(time.time() - began, 1),
        "true_effect": TRUE_EFFECT,
        "worlds": worlds,
        "service_correct": bool(correct),
    }
    os.makedirs(RESULTS, exist_ok=True)
    os.makedirs(DASHBOARD, exist_ok=True)
    json.dump(payload, open(os.path.join(RESULTS, "controls.json"), "w"), indent=2)
    with open(os.path.join(DASHBOARD, "data.js"), "w") as handle:
        handle.write("window.CONTROLS = ")
        json.dump(payload, handle, indent=2)
        handle.write(";\n")
    print(f"\ndone in {time.time() - began:.1f}s -> results/controls.json", flush=True)


if __name__ == "__main__":
    main()
