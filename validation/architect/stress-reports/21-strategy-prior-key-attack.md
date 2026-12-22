# 21-strategy-prior-key-attack

Status: **PASS**

Attempts to answer unseen questions from global and same-objective architecture-strategy priors while ignoring the scenario.

## Metrics

~~~json
{
  "foundation": {
    "global_attack": {
      "informative_items": 138,
      "accuracy": 0.3261,
      "chance": 0.25,
      "excess": 0.0761,
      "per_form": {
        "a": {
          "n": 47,
          "accuracy": 0.2979
        },
        "b": {
          "n": 46,
          "accuracy": 0.3913
        },
        "c": {
          "n": 45,
          "accuracy": 0.2889
        }
      }
    },
    "same_objective_attack": {
      "informative_items": 116,
      "accuracy": 0.3103,
      "chance": 0.25,
      "excess": 0.0603,
      "per_form": {
        "a": {
          "n": 40,
          "accuracy": 0.3
        },
        "b": {
          "n": 40,
          "accuracy": 0.35
        },
        "c": {
          "n": 36,
          "accuracy": 0.2778
        }
      }
    },
    "top_global_strategy_priors": [
      [
        "stronger_model",
        -1.179,
        [
          1.0,
          12.0
        ]
      ],
      [
        "sequential",
        -0.965,
        [
          2.0,
          19.0
        ]
      ],
      [
        "sandbox",
        -0.865,
        [
          2.0,
          17.0
        ]
      ],
      [
        "provenance",
        0.604,
        [
          48.0,
          57.0
        ]
      ],
      [
        "cache",
        -0.486,
        [
          2.0,
          11.0
        ]
      ],
      [
        "tool_search",
        0.47,
        [
          2.0,
          3.0
        ]
      ],
      [
        "least_privilege",
        0.388,
        [
          7.0,
          12.0
        ]
      ],
      [
        "escalation",
        0.379,
        [
          19.0,
          33.0
        ]
      ],
      [
        "structured_output",
        0.378,
        [
          27.0,
          47.0
        ]
      ],
      [
        "human_gate",
        0.338,
        [
          27.0,
          50.0
        ]
      ],
      [
        "fixed_workflow",
        -0.318,
        [
          8.0,
          36.0
        ]
      ],
      [
        "prompt_guidance",
        -0.293,
        [
          25.0,
          109.0
        ]
      ],
      [
        "parallel",
        0.288,
        [
          17.0,
          34.0
        ]
      ],
      [
        "checkpoint",
        0.223,
        [
          10.0,
          22.0
        ]
      ],
      [
        "plan_mode",
        -0.223,
        [
          3.0,
          12.0
        ]
      ]
    ]
  },
  "professional": {
    "global_attack": {
      "informative_items": 75,
      "accuracy": 0.2933,
      "chance": 0.25,
      "excess": 0.0433,
      "per_form": {
        "a": {
          "n": 40,
          "accuracy": 0.3
        },
        "b": {
          "n": 35,
          "accuracy": 0.2857
        }
      }
    },
    "same_objective_attack": {
      "informative_items": 66,
      "accuracy": 0.2879,
      "chance": 0.25,
      "excess": 0.0379,
      "per_form": {
        "a": {
          "n": 37,
          "accuracy": 0.2432
        },
        "b": {
          "n": 29,
          "accuracy": 0.3448
        }
      }
    },
    "top_global_strategy_priors": [
      [
        "escalation",
        0.758,
        [
          8.0,
          7.0
        ]
      ],
      [
        "sequential",
        -0.693,
        [
          2.0,
          14.0
        ]
      ],
      [
        "prompt_guidance",
        -0.608,
        [
          23.0,
          146.0
        ]
      ],
      [
        "plan_mode",
        0.47,
        [
          2.0,
          3.0
        ]
      ],
      [
        "evaluation",
        0.414,
        [
          45.0,
          74.0
        ]
      ],
      [
        "provenance",
        0.405,
        [
          18.0,
          30.0
        ]
      ],
      [
        "stronger_model",
        0.383,
        [
          11.0,
          19.0
        ]
      ],
      [
        "human_gate",
        0.354,
        [
          26.0,
          47.0
        ]
      ],
      [
        "mcp",
        0.288,
        [
          12.0,
          24.0
        ]
      ],
      [
        "fixed_workflow",
        -0.281,
        [
          10.0,
          43.0
        ]
      ],
      [
        "parallel",
        0.267,
        [
          16.0,
          33.0
        ]
      ],
      [
        "least_privilege",
        0.26,
        [
          12.0,
          25.0
        ]
      ],
      [
        "hard_enforcement",
        0.236,
        [
          19.0,
          41.0
        ]
      ],
      [
        "retrieval_grounding",
        0.234,
        [
          12.0,
          26.0
        ]
      ],
      [
        "checkpoint",
        0.223,
        [
          5.0,
          11.0
        ]
      ]
    ]
  }
}
~~~
