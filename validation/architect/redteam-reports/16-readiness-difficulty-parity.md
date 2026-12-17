# 16-readiness-difficulty-parity

Status: **PASS**

Checks that unseen forms are not materially easier than training or each other.

## Metrics

{
  "foundation": {
    "training_mean_complexity": 1.969,
    "training_sd": 0.704,
    "forms": {
      "a": {
        "items": 60,
        "mean_complexity": 1.93,
        "z_vs_training": -0.055,
        "decision_rate": 0.7,
        "zero_constraint_family_rate": 0.033
      },
      "b": {
        "items": 60,
        "mean_complexity": 1.951,
        "z_vs_training": -0.026,
        "decision_rate": 0.733,
        "zero_constraint_family_rate": 0.05
      },
      "c": {
        "items": 60,
        "mean_complexity": 2.097,
        "z_vs_training": 0.182,
        "decision_rate": 0.767,
        "zero_constraint_family_rate": 0.033
      }
    }
  },
  "professional": {
    "training_mean_complexity": 2.122,
    "training_sd": 0.698,
    "forms": {
      "a": {
        "items": 63,
        "mean_complexity": 2.093,
        "z_vs_training": -0.043,
        "decision_rate": 0.762,
        "zero_constraint_family_rate": 0.032
      },
      "b": {
        "items": 63,
        "mean_complexity": 2.137,
        "z_vs_training": 0.021,
        "decision_rate": 0.889,
        "zero_constraint_family_rate": 0.063
      }
    }
  }
}
