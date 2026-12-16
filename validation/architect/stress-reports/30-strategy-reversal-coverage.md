# 30-strategy-reversal-coverage

Status: **PASS**

Requires objectives to teach conditional strategy use: a technique should be correct under some hinges and wrong under others.

## Metrics

~~~json
{
  "foundation": {
    "eligible_objectives": 30,
    "covered_objectives": 26,
    "coverage": 0.8667,
    "missing_objectives": [
      "2.1",
      "2.5",
      "3.5",
      "4.2"
    ],
    "details": {
      "1.1": {
        "items": 7,
        "classified_questions": 6,
        "reversible_strategies": [
          "hard_enforcement",
          "retry"
        ]
      },
      "1.2": {
        "items": 11,
        "classified_questions": 11,
        "reversible_strategies": [
          "fixed_workflow",
          "parallel",
          "prompt_guidance",
          "provenance",
          "retry",
          "subagent"
        ]
      },
      "1.3": {
        "items": 8,
        "classified_questions": 8,
        "reversible_strategies": [
          "prompt_guidance",
          "provenance",
          "subagent"
        ]
      },
      "1.4": {
        "items": 8,
        "classified_questions": 8,
        "reversible_strategies": [
          "hard_enforcement",
          "human_gate",
          "mcp",
          "provenance"
        ]
      },
      "1.5": {
        "items": 9,
        "classified_questions": 9,
        "reversible_strategies": [
          "hard_enforcement",
          "mcp"
        ]
      },
      "1.6": {
        "items": 10,
        "classified_questions": 10,
        "reversible_strategies": [
          "dynamic_orchestration",
          "fixed_workflow",
          "parallel",
          "prompt_guidance",
          "provenance",
          "structured_output"
        ]
      },
      "1.7": {
        "items": 9,
        "classified_questions": 9,
        "reversible_strategies": [
          "checkpoint",
          "parallel"
        ]
      },
      "2.1": {
        "items": 9,
        "classified_questions": 6,
        "reversible_strategies": []
      },
      "2.2": {
        "items": 7,
        "classified_questions": 7,
        "reversible_strategies": [
          "hard_enforcement",
          "retry",
          "structured_output",
          "subagent"
        ]
      },
      "2.3": {
        "items": 9,
        "classified_questions": 9,
        "reversible_strategies": [
          "dynamic_orchestration",
          "provenance",
          "retrieval_grounding"
        ]
      },
      "2.4": {
        "items": 9,
        "classified_questions": 9,
        "reversible_strategies": [
          "fixed_workflow",
          "mcp",
          "structured_output"
        ]
      },
      "2.5": {
        "items": 8,
        "classified_questions": 4,
        "reversible_strategies": []
      },
      "3.1": {
        "items": 10,
        "classified_questions": 8,
        "reversible_strategies": [
          "prompt_guidance"
        ]
      },
      "3.2": {
        "items": 12,
        "classified_questions": 10,
        "reversible_strategies": [
          "hard_enforcement",
          "human_gate",
          "least_privilege",
          "prompt_guidance"
        ]
      },
      "3.3": {
        "items": 7,
        "classified_questions": 5,
        "reversible_strategies": [
          "prompt_guidance"
        ]
      },
      "3.4": {
        "items": 8,
        "classified_questions": 8,
        "reversible_strategies": [
          "direct_execution",
          "plan_mode",
          "subagent"
        ]
      },
      "3.5": {
        "items": 10,
        "classified_questions": 8,
        "reversible_strategies": []
      },
      "3.6": {
        "items": 12,
        "classified_questions": 11,
        "reversible_strategies": [
          "hard_enforcement",
          "human_gate",
          "prompt_guidance",
          "sandbox",
          "structured_output"
        ]
      },
      "4.1": {
        "items": 11,
        "classified_questions": 10,
        "reversible_strategies": [
          "evaluation",
          "parallel",
          "prompt_guidance"
        ]
      },
      "4.2": {
        "items": 10,
        "classified_questions": 7,
        "reversible_strategies": []
      },
      "4.3": {
        "items": 9,
        "classified_questions": 9,
        "reversible_strategies": [
          "provenance",
          "structured_output"
        ]
      },
      "4.4": {
        "items": 8,
        "classified_questions": 7,
        "reversible_strategies": [
          "fixed_workflow",
          "provenance",
          "retry",
          "structured_output"
        ]
      },
      "4.5": {
        "items": 9,
        "classified_questions": 9,
        "reversible_strategies": [
          "batch"
        ]
      },
      "4.6": {
        "items": 11,
        "classified_questions": 9,
        "reversible_strategies": [
          "parallel",
          "prompt_guidance",
          "provenance",
          "subagent"
        ]
      },
      "5.1": {
        "items": 12,
        "classified_questions": 8,
        "reversible_strategies": [
          "provenance",
          "subagent"
        ]
      },
      "5.2": {
        "items": 13,
        "classified_questions": 10,
        "reversible_strategies": [
          "escalation",
          "human_gate"
        ]
      },
      "5.3": {
        "items": 13,
        "classified_questions": 10,
        "reversible_strategies": [
          "provenance",
          "retry",
          "structured_output",
          "subagent"
        ]
      },
      "5.4": {
        "items": 11,
        "classified_questions": 7,
        "reversible_strategies": [
          "cache",
          "prompt_guidance",
          "provenance",
          "subagent"
        ]
      },
      "5.5": {
        "items": 7,
        "classified_questions": 6,
        "reversible_strategies": [
          "evaluation"
        ]
      },
      "5.6": {
        "items": 11,
        "classified_questions": 9,
        "reversible_strategies": [
          "provenance",
          "retrieval_grounding",
          "subagent"
        ]
      }
    }
  },
  "professional": {
    "eligible_objectives": 25,
    "covered_objectives": 25,
    "coverage": 1.0,
    "missing_objectives": [],
    "details": {
      "1.2": {
        "items": 6,
        "classified_questions": 6,
        "reversible_strategies": [
          "hard_enforcement",
          "provenance",
          "structured_output"
        ]
      },
      "1.4": {
        "items": 7,
        "classified_questions": 7,
        "reversible_strategies": [
          "dynamic_orchestration",
          "human_gate",
          "parallel",
          "prompt_guidance",
          "sequential",
          "subagent"
        ]
      },
      "1.5": {
        "items": 7,
        "classified_questions": 6,
        "reversible_strategies": [
          "fixed_workflow",
          "stronger_model",
          "subagent"
        ]
      },
      "1.6": {
        "items": 6,
        "classified_questions": 4,
        "reversible_strategies": [
          "batch",
          "cheaper_faster_model"
        ]
      },
      "2.1": {
        "items": 8,
        "classified_questions": 8,
        "reversible_strategies": [
          "batch",
          "cheaper_faster_model",
          "evaluation",
          "least_privilege",
          "prompt_guidance",
          "stronger_model"
        ]
      },
      "2.2": {
        "items": 6,
        "classified_questions": 6,
        "reversible_strategies": [
          "fixed_workflow",
          "prompt_guidance"
        ]
      },
      "2.3": {
        "items": 6,
        "classified_questions": 4,
        "reversible_strategies": [
          "prompt_guidance"
        ]
      },
      "2.4": {
        "items": 7,
        "classified_questions": 5,
        "reversible_strategies": [
          "cache",
          "prompt_guidance"
        ]
      },
      "3.1": {
        "items": 6,
        "classified_questions": 6,
        "reversible_strategies": [
          "hard_enforcement",
          "human_gate",
          "least_privilege",
          "mcp"
        ]
      },
      "3.3": {
        "items": 7,
        "classified_questions": 6,
        "reversible_strategies": [
          "batch",
          "cache",
          "cheaper_faster_model",
          "evaluation",
          "prompt_guidance"
        ]
      },
      "3.4": {
        "items": 8,
        "classified_questions": 8,
        "reversible_strategies": [
          "evaluation",
          "provenance"
        ]
      },
      "3.6": {
        "items": 6,
        "classified_questions": 6,
        "reversible_strategies": [
          "provenance",
          "retrieval_grounding",
          "tool_search"
        ]
      },
      "3.8": {
        "items": 7,
        "classified_questions": 7,
        "reversible_strategies": [
          "cache",
          "least_privilege",
          "structured_output",
          "tool_search"
        ]
      },
      "4.1": {
        "items": 6,
        "classified_questions": 6,
        "reversible_strategies": [
          "batch",
          "evaluation",
          "human_gate"
        ]
      },
      "4.2": {
        "items": 6,
        "classified_questions": 4,
        "reversible_strategies": [
          "evaluation",
          "human_gate"
        ]
      },
      "4.3": {
        "items": 8,
        "classified_questions": 8,
        "reversible_strategies": [
          "evaluation",
          "fixed_workflow",
          "prompt_guidance"
        ]
      },
      "4.5": {
        "items": 7,
        "classified_questions": 7,
        "reversible_strategies": [
          "batch",
          "cache",
          "parallel"
        ]
      },
      "4.6": {
        "items": 8,
        "classified_questions": 7,
        "reversible_strategies": [
          "evaluation",
          "provenance"
        ]
      },
      "5.1": {
        "items": 6,
        "classified_questions": 6,
        "reversible_strategies": [
          "hard_enforcement",
          "human_gate",
          "sandbox",
          "structured_output"
        ]
      },
      "5.3": {
        "items": 6,
        "classified_questions": 6,
        "reversible_strategies": [
          "hard_enforcement",
          "human_gate",
          "structured_output"
        ]
      },
      "5.4": {
        "items": 7,
        "classified_questions": 5,
        "reversible_strategies": [
          "hard_enforcement",
          "prompt_guidance",
          "structured_output"
        ]
      },
      "6.1": {
        "items": 6,
        "classified_questions": 6,
        "reversible_strategies": [
          "evaluation",
          "retrieval_grounding",
          "stronger_model"
        ]
      },
      "6.3": {
        "items": 8,
        "classified_questions": 7,
        "reversible_strategies": [
          "cache",
          "stronger_model"
        ]
      },
      "7.1": {
        "items": 8,
        "classified_questions": 7,
        "reversible_strategies": [
          "hard_enforcement",
          "prompt_guidance",
          "sandbox"
        ]
      },
      "7.3": {
        "items": 6,
        "classified_questions": 6,
        "reversible_strategies": [
          "retry",
          "structured_output"
        ]
      }
    }
  }
}
~~~
