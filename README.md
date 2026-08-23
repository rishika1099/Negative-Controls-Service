# Negative Controls as a Service

Auto-propose the falsification tests your observational analysis should have failed, run
them, and report how much unmeasured confounding would flip the conclusion. A causal claim
from observational data lives entirely in its assumptions, and the load-bearing one, no
unmeasured confounding, is untestable directly, but it leaves fingerprints. This finds
them automatically.

## What it runs

- **the effect**: the adjusted treatment effect with a confidence interval
- **negative controls**: the same adjusted analysis applied to a negative-control outcome
  (which the treatment cannot affect) and a negative-control exposure (which cannot affect
  the outcome). A non-zero estimate on either is direct evidence of residual confounding,
  because there is no real effect for it to find.
- **sensitivity**: the E-value (how strong a hidden confounder would need to be to explain
  the effect away) and a bias curve.

## Validated against known truth

Two worlds with the same true treatment effect (0.8), one clean and one with a hidden
confounder:

| | Clean | Confounded |
|---|---|---|
| effect estimate | 0.78 (bias -0.02) | 2.39 (bias +1.59) |
| control OUTCOME (want 0) | +0.05 | +1.59 |
| control EXPOSURE (want 0) | -0.02 | +1.97 |
| negative controls | silent | **fired** |
| E-value | 3.08 | 4.29 |

**The controls stay silent in the clean world and fire in the confounded one.** In the
confounded world the treatment appears to affect a negative-control outcome by
+1.59, impossible for a real effect, directly exposing the residual confounding
that also inflated the main estimate from 0.8 to 2.39. In the clean world both
controls sit at zero and the estimate is unbiased.

## Why the E-value alone is not enough

Note the confounded effect has the **higher** E-value (4.29 vs 3.08). Because the E-value
grows with the size of the estimate, a badly confounded, inflated effect looks more robust
by that measure alone, exactly backwards. The negative controls catch what the E-value
misses, because they respond to the confounding directly rather than to the magnitude of a
possibly spurious effect. The two belong together, and the service runs both.

Any observational result shipped without these tests is decoration.

## Running it

```bash
pip install -r requirements.txt
python3 run_controls.py
python3 -m http.server 8958 --directory dashboard
```

## Layout

```
run_controls.py           analyse both worlds, run controls, check the verdict
controls/
  simulate.py             observational study with measured + optional hidden confounder
  analyze.py              adjusted effects, negative controls, E-value, sensitivity curve
  config.py               sample size, seeding
dashboard/                self-contained, no build step, no CDN
```
