# 12-blind-surface-key-attack

Status: **FAIL**

Trains a content-blind option-style attacker on training and tries to guess held-out keys.

## Findings

- Professional: blind surface-only key attack scores 41.1% vs 25.0% chance (+16.1%).

## Metrics

{
  "foundation": {
    "heldout_single_answer_n": 171,
    "accuracy": 0.3333,
    "chance": 0.25,
    "excess": 0.0833,
    "feature_weights": [
      0.017,
      0.186,
      0.289,
      0.143,
      0.241,
      0.101,
      -0.118,
      0.02,
      -0.234,
      0.596,
      0.0,
      -0.037,
      -0.017
    ],
    "per_form": {
      "a": {
        "n": 57,
        "accuracy": 0.386,
        "chance": 0.25
      },
      "b": {
        "n": 57,
        "accuracy": 0.2807,
        "chance": 0.25
      },
      "c": {
        "n": 57,
        "accuracy": 0.3333,
        "chance": 0.25
      }
    }
  },
  "professional": {
    "heldout_single_answer_n": 95,
    "accuracy": 0.4105,
    "chance": 0.25,
    "excess": 0.1605,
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
        "accuracy": 0.3469,
        "chance": 0.25
      },
      "b": {
        "n": 46,
        "accuracy": 0.4783,
        "chance": 0.25
      }
    }
  }
}
