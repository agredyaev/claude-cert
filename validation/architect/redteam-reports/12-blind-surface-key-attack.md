# 12-blind-surface-key-attack

Status: **PASS**

Trains a content-blind option-style attacker on training and tries to guess held-out keys.

## Metrics

{
  "foundation": {
    "heldout_single_answer_n": 171,
    "accuracy": 0.345,
    "chance": 0.25,
    "excess": 0.095,
    "feature_weights": [
      0.008,
      0.176,
      0.324,
      0.167,
      0.262,
      0.089,
      -0.125,
      0.003,
      -0.234,
      0.589,
      0.0,
      -0.039,
      -0.025
    ],
    "per_form": {
      "a": {
        "n": 57,
        "accuracy": 0.386,
        "chance": 0.25
      },
      "b": {
        "n": 57,
        "accuracy": 0.2982,
        "chance": 0.25
      },
      "c": {
        "n": 57,
        "accuracy": 0.3509,
        "chance": 0.25
      }
    }
  },
  "professional": {
    "heldout_single_answer_n": 95,
    "accuracy": 0.2842,
    "chance": 0.25,
    "excess": 0.0342,
    "feature_weights": [
      0.019,
      0.125,
      0.25,
      0.108,
      0.222,
      0.127,
      -0.219,
      -0.031,
      -0.099,
      0.463,
      0.312,
      0.005,
      -0.029
    ],
    "per_form": {
      "a": {
        "n": 49,
        "accuracy": 0.2245,
        "chance": 0.25
      },
      "b": {
        "n": 46,
        "accuracy": 0.3478,
        "chance": 0.25
      }
    }
  }
}
