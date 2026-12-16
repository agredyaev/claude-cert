# 23-objective-key-strategy-concentration

Status: **PASS**

Detects unintended one-strategy objectives while exempting official tasks explicitly scoped to that mechanism.

## Metrics

~~~json
{
  "foundation": {
    "eligible_objectives": 24,
    "mechanism_specific_exemptions": [
      [
        "1.2",
        [
          "subagent"
        ],
        0.2,
        [
          "dynamic_orchestration",
          "subagent"
        ]
      ],
      [
        "1.3",
        [
          "subagent"
        ],
        0.286,
        [
          "subagent"
        ]
      ],
      [
        "1.5",
        [
          "hard_enforcement"
        ],
        0.5,
        [
          "hard_enforcement"
        ]
      ],
      [
        "3.1",
        [
          "prompt_guidance"
        ],
        0.857,
        [
          "prompt_guidance"
        ]
      ],
      [
        "3.4",
        [
          "plan_mode"
        ],
        0.4,
        [
          "direct_execution",
          "plan_mode"
        ]
      ],
      [
        "4.3",
        [
          "structured_output"
        ],
        0.4,
        [
          "structured_output"
        ]
      ],
      [
        "4.5",
        [
          "batch"
        ],
        0.625,
        [
          "batch"
        ]
      ],
      [
        "5.2",
        [
          "escalation",
          "human_gate"
        ],
        1.0,
        [
          "escalation",
          "human_gate"
        ]
      ],
      [
        "5.6",
        [
          "provenance"
        ],
        0.556,
        [
          "provenance"
        ]
      ]
    ],
    "non_exempt_eligible": 15,
    "concentrated_objectives": 1,
    "rate": 0.0667,
    "details": [
      [
        "5.5",
        7,
        5,
        [
          "evaluation"
        ],
        0.6
      ]
    ]
  },
  "professional": {
    "eligible_objectives": 18,
    "mechanism_specific_exemptions": [
      [
        "4.1",
        [
          "evaluation"
        ],
        0.2,
        [
          "evaluation"
        ]
      ]
    ],
    "non_exempt_eligible": 17,
    "concentrated_objectives": 0,
    "rate": 0.0,
    "details": []
  }
}
~~~
