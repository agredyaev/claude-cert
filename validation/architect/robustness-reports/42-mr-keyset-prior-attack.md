# 42-mr-keyset-prior-attack

Status: **PASS**

Tests whether multiple-response answer-letter combinations are predictable from same-objective training priors.

## Metrics

~~~json
{
  "foundation": {
    "heldout_mr_items": 2,
    "exact_accuracy": 0.5,
    "random_combination_baseline": 0.1,
    "excess": 0.4,
    "ceiling_excess": 0.12,
    "per_form": {
      "a": {
        "n": 1,
        "exact_accuracy": 1.0
      },
      "b": {
        "n": 1,
        "exact_accuracy": 0.0
      },
      "c": {
        "n": 0,
        "exact_accuracy": 0.0
      }
    }
  },
  "professional": {
    "heldout_mr_items": 17,
    "exact_accuracy": 0.0588,
    "random_combination_baseline": 0.0588,
    "excess": -0.0,
    "ceiling_excess": 0.12,
    "per_form": {
      "a": {
        "n": 9,
        "exact_accuracy": 0.0
      },
      "b": {
        "n": 8,
        "exact_accuracy": 0.125
      }
    }
  }
}
~~~
