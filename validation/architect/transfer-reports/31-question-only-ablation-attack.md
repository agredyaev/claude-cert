# 31-question-only-ablation-attack

Status: **PASS**

Removes the scenario and tries to recover held-out keys from question wording alone.

## Metrics

~~~json
{
  "foundation": {
    "items": 96,
    "accuracy": 0.1771,
    "random_baseline": 0.25,
    "excess": -0.0729,
    "ceiling_excess": 0.1,
    "per_form": {
      "a": {
        "n": 34,
        "accuracy": 0.2353
      },
      "b": {
        "n": 37,
        "accuracy": 0.1622
      },
      "c": {
        "n": 25,
        "accuracy": 0.12
      }
    }
  },
  "professional": {
    "items": 39,
    "accuracy": 0.2564,
    "random_baseline": 0.25,
    "excess": 0.0064,
    "ceiling_excess": 0.1,
    "per_form": {
      "a": {
        "n": 20,
        "accuracy": 0.25
      },
      "b": {
        "n": 19,
        "accuracy": 0.2632
      }
    }
  }
}
~~~
