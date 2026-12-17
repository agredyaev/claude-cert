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
    "items": 40,
    "accuracy": 0.3,
    "random_baseline": 0.25,
    "excess": 0.05,
    "ceiling_excess": 0.1,
    "per_form": {
      "a": {
        "n": 21,
        "accuracy": 0.3333
      },
      "b": {
        "n": 19,
        "accuracy": 0.2632
      }
    }
  }
}
~~~
