# 21-strategy-prior-key-attack

Status: **FAIL**

Attempts to answer unseen questions from global and same-objective architecture-strategy priors while ignoring the scenario.

## Findings

- Professional: same-objective strategy-prior attacker scores 37.1% on 70 informative held-out singles vs 25% chance (+12.1%).

## Metrics

~~~json
{
  "foundation": {
    "global_attack": {
      "informative_items": 138,
      "accuracy": 0.3406,
      "chance": 0.25,
      "excess": 0.0906,
      "per_form": {
        "a": {
          "n": 46,
          "accuracy": 0.3043
        },
        "b": {
          "n": 47,
          "accuracy": 0.383
        },
        "c": {
          "n": 45,
          "accuracy": 0.3333
        }
      }
    },
    "same_objective_attack": {
      "informative_items": 117,
      "accuracy": 0.2991,
      "chance": 0.25,
      "excess": 0.0491,
      "per_form": {
        "a": {
          "n": 41,
          "accuracy": 0.2195
        },
        "b": {
          "n": 42,
          "accuracy": 0.3571
        },
        "c": {
          "n": 34,
          "accuracy": 0.3235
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
        "provenance",
        0.58,
        [
          46.0,
          57.0
        ]
      ],
      [
        "sandbox",
        -0.511,
        [
          3.0,
          17.0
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
        "cache",
        -0.405,
        [
          2.0,
          10.0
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
        0.375,
        [
          28.0,
          49.0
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
        "least_privilege",
        0.336,
        [
          7.0,
          13.0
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
        0.244,
        [
          15.0,
          32.0
        ]
      ],
      [
        "retrieval_grounding",
        0.208,
        [
          8.0,
          18.0
        ]
      ],
      [
        "checkpoint",
        0.192,
        [
          10.0,
          23.0
        ]
      ]
    ]
  },
  "professional": {
    "global_attack": {
      "informative_items": 79,
      "accuracy": 0.3291,
      "chance": 0.25,
      "excess": 0.0791,
      "per_form": {
        "a": {
          "n": 41,
          "accuracy": 0.3171
        },
        "b": {
          "n": 38,
          "accuracy": 0.3421
        }
      }
    },
    "same_objective_attack": {
      "informative_items": 70,
      "accuracy": 0.3714,
      "chance": 0.25,
      "excess": 0.1214,
      "per_form": {
        "a": {
          "n": 38,
          "accuracy": 0.3421
        },
        "b": {
          "n": 32,
          "accuracy": 0.4062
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
