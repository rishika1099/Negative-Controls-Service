window.CONTROLS = {
  "generated": "2026-08-23T23:09:00Z",
  "runtime_seconds": 0.0,
  "true_effect": 0.8,
  "worlds": {
    "clean": {
      "u_strength": 0.0,
      "true_effect": 0.8,
      "effect": {
        "estimate": 0.7845482406721664,
        "se": 0.03678569082340301,
        "ci_low": 0.7124482866582965,
        "ci_high": 0.8566481946860364,
        "significant": true
      },
      "negative_controls": {
        "control_outcome": {
          "estimate": 0.04662065677981698,
          "se": 0.0367190597860349,
          "ci_low": -0.025348700400811434,
          "ci_high": 0.11859001396044538,
          "significant": false
        },
        "control_exposure": {
          "estimate": -0.01723979166421762,
          "se": 0.03785625219615828,
          "ci_low": -0.09143804596868783,
          "ci_high": 0.0569584626402526,
          "significant": false
        },
        "any_fired": false
      },
      "e_value": 3.082,
      "sensitivity": {
        "grid": [
          {
            "gamma": 0.0,
            "adjusted_effect": 0.7845,
            "explained_away": false
          },
          {
            "gamma": 0.1,
            "adjusted_effect": 0.7787,
            "explained_away": false
          },
          {
            "gamma": 0.2,
            "adjusted_effect": 0.7611,
            "explained_away": false
          },
          {
            "gamma": 0.3,
            "adjusted_effect": 0.7318,
            "explained_away": false
          },
          {
            "gamma": 0.4,
            "adjusted_effect": 0.6908,
            "explained_away": false
          },
          {
            "gamma": 0.5,
            "adjusted_effect": 0.6381,
            "explained_away": false
          },
          {
            "gamma": 0.6,
            "adjusted_effect": 0.5737,
            "explained_away": false
          },
          {
            "gamma": 0.7,
            "adjusted_effect": 0.4975,
            "explained_away": false
          },
          {
            "gamma": 0.8,
            "adjusted_effect": 0.4097,
            "explained_away": false
          },
          {
            "gamma": 0.9,
            "adjusted_effect": 0.3101,
            "explained_away": false
          },
          {
            "gamma": 1.0,
            "adjusted_effect": 0.1988,
            "explained_away": false
          },
          {
            "gamma": 1.1,
            "adjusted_effect": 0.0758,
            "explained_away": false
          },
          {
            "gamma": 1.2,
            "adjusted_effect": 0.0,
            "explained_away": true
          },
          {
            "gamma": 1.3,
            "adjusted_effect": 0.0,
            "explained_away": true
          },
          {
            "gamma": 1.4,
            "adjusted_effect": 0.0,
            "explained_away": true
          },
          {
            "gamma": 1.5,
            "adjusted_effect": 0.0,
            "explained_away": true
          }
        ],
        "robustness_gamma": 1.2
      },
      "bias": -0.0155
    },
    "confounded": {
      "u_strength": 1.5,
      "true_effect": 0.8,
      "effect": {
        "estimate": 2.3851078005746995,
        "se": 0.053352491797845854,
        "ci_low": 2.2805369166509215,
        "ci_high": 2.4896786844984775,
        "significant": true
      },
      "negative_controls": {
        "control_outcome": {
          "estimate": 1.5895090046798588,
          "se": 0.052727089108933,
          "ci_low": 1.4861639100263502,
          "ci_high": 1.6928540993333674,
          "significant": true
        },
        "control_exposure": {
          "estimate": 1.9655918295350026,
          "se": 0.0655938141374191,
          "ci_low": 1.837027953825661,
          "ci_high": 2.094155705244344,
          "significant": true
        },
        "any_fired": true
      },
      "e_value": 4.285,
      "sensitivity": {
        "grid": [
          {
            "gamma": 0.0,
            "adjusted_effect": 2.3851,
            "explained_away": false
          },
          {
            "gamma": 0.1,
            "adjusted_effect": 2.3729,
            "explained_away": false
          },
          {
            "gamma": 0.2,
            "adjusted_effect": 2.3361,
            "explained_away": false
          },
          {
            "gamma": 0.3,
            "adjusted_effect": 2.2749,
            "explained_away": false
          },
          {
            "gamma": 0.4,
            "adjusted_effect": 2.1891,
            "explained_away": false
          },
          {
            "gamma": 0.5,
            "adjusted_effect": 2.0789,
            "explained_away": false
          },
          {
            "gamma": 0.6,
            "adjusted_effect": 1.9442,
            "explained_away": false
          },
          {
            "gamma": 0.7,
            "adjusted_effect": 1.785,
            "explained_away": false
          },
          {
            "gamma": 0.8,
            "adjusted_effect": 1.6012,
            "explained_away": false
          },
          {
            "gamma": 0.9,
            "adjusted_effect": 1.393,
            "explained_away": false
          },
          {
            "gamma": 1.0,
            "adjusted_effect": 1.1603,
            "explained_away": false
          },
          {
            "gamma": 1.1,
            "adjusted_effect": 0.9031,
            "explained_away": false
          },
          {
            "gamma": 1.2,
            "adjusted_effect": 0.6214,
            "explained_away": false
          },
          {
            "gamma": 1.3,
            "adjusted_effect": 0.3152,
            "explained_away": false
          },
          {
            "gamma": 1.4,
            "adjusted_effect": 0.0,
            "explained_away": true
          },
          {
            "gamma": 1.5,
            "adjusted_effect": 0.0,
            "explained_away": true
          }
        ],
        "robustness_gamma": 1.4
      },
      "bias": 1.5851
    }
  },
  "service_correct": true
};
