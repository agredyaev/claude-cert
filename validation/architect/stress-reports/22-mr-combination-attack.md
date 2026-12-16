# 22-mr-combination-attack

Status: **PASS**

Tests whether multiple-response keys can be reconstructed from answer-strategy priors without scenario reasoning.

## Metrics

~~~json
{
  "foundation": {
    "informative_mr_items": 7,
    "element_accuracy": 0.6429,
    "element_random_baseline": 0.4,
    "exact_accuracy": 0.2857,
    "exact_random_baseline": 0.1,
    "per_form": {
      "a": {
        "n": 3,
        "exact_accuracy": 0.0
      },
      "b": {
        "n": 2,
        "exact_accuracy": 0.5
      },
      "c": {
        "n": 2,
        "exact_accuracy": 0.5
      }
    }
  },
  "professional": {
    "informative_mr_items": 30,
    "element_accuracy": 0.5529,
    "element_random_baseline": 0.5022,
    "exact_accuracy": 0.1,
    "exact_random_baseline": 0.0678,
    "per_form": {
      "a": {
        "n": 14,
        "exact_accuracy": 0.0
      },
      "b": {
        "n": 16,
        "exact_accuracy": 0.1875
      }
    }
  }
}
~~~
