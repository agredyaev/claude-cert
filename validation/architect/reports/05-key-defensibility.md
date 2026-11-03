# 05-key-defensibility

**Status:** PASS

Answer-key integrity plus current-document freshness for evolving Claude product behavior.

## Findings

- None.

## Metrics

~~~json
{
  "structural_errors": 0,
  "sensitive_term_occurrences": {
    "updatedToolOutput": 13,
    "updatedMCPToolOutput": 7,
    ".claude/commands/": 18,
    "allowedTools": 53,
    "bypassPermissions": 82,
    "Message Batches API": 63,
    "--resume": 18,
    "--bare": 5,
    "fork_session": 12,
    "tool_choice": 126,
    "Agent tool": 31
  },
  "current_docs_review": true,
  "missing_review_markers": [],
  "source_matrix": true,
  "source_matrix_missing": [],
  "non_official_sources": [],
  "stale_hits": {},
  "volatile_claims": {
    "foundation": {
      "critical_count": 0,
      "review_count": 16,
      "critical": [],
      "review": [
        {
          "id": "f1-004",
          "task_id": "1.5",
          "signals": [
            "api_field"
          ]
        },
        {
          "id": "f1-056",
          "task_id": "1.1",
          "signals": [
            "api_field"
          ]
        },
        {
          "id": "f1-057",
          "task_id": "1.3",
          "signals": [
            "api_field"
          ]
        },
        {
          "id": "f1-058",
          "task_id": "1.1",
          "signals": [
            "api_field"
          ]
        },
        {
          "id": "f1-071",
          "task_id": "1.7",
          "signals": [
            "cli_flag"
          ]
        },
        {
          "id": "f1-077",
          "task_id": "1.1",
          "signals": [
            "api_field"
          ]
        },
        {
          "id": "f1-090",
          "task_id": "1.7",
          "signals": [
            "cli_flag"
          ]
        },
        {
          "id": "f2-034",
          "task_id": "2.3",
          "signals": [
            "api_field"
          ]
        },
        {
          "id": "f3-027",
          "task_id": "3.6",
          "signals": [
            "cli_flag"
          ]
        },
        {
          "id": "f3-033",
          "task_id": "3.6",
          "signals": [
            "cli_flag"
          ]
        },
        {
          "id": "f3-042",
          "task_id": "3.6",
          "signals": [
            "cli_flag"
          ]
        },
        {
          "id": "f4-004",
          "task_id": "4.5",
          "signals": [
            "operational_limit"
          ]
        },
        {
          "id": "f4-009",
          "task_id": "4.3",
          "signals": [
            "api_field"
          ]
        },
        {
          "id": "f4-031",
          "task_id": "4.3",
          "signals": [
            "api_field"
          ]
        },
        {
          "id": "f4-090",
          "task_id": "4.3",
          "signals": [
            "api_field"
          ]
        },
        {
          "id": "f4-093",
          "task_id": "4.5",
          "signals": [
            "operational_limit"
          ]
        }
      ],
      "review_sample": [
        {
          "id": "f1-004",
          "task_id": "1.5",
          "signals": [
            "api_field"
          ]
        },
        {
          "id": "f1-056",
          "task_id": "1.1",
          "signals": [
            "api_field"
          ]
        },
        {
          "id": "f1-057",
          "task_id": "1.3",
          "signals": [
            "api_field"
          ]
        },
        {
          "id": "f1-058",
          "task_id": "1.1",
          "signals": [
            "api_field"
          ]
        },
        {
          "id": "f1-071",
          "task_id": "1.7",
          "signals": [
            "cli_flag"
          ]
        },
        {
          "id": "f1-077",
          "task_id": "1.1",
          "signals": [
            "api_field"
          ]
        },
        {
          "id": "f1-090",
          "task_id": "1.7",
          "signals": [
            "cli_flag"
          ]
        },
        {
          "id": "f2-034",
          "task_id": "2.3",
          "signals": [
            "api_field"
          ]
        },
        {
          "id": "f3-027",
          "task_id": "3.6",
          "signals": [
            "cli_flag"
          ]
        },
        {
          "id": "f3-033",
          "task_id": "3.6",
          "signals": [
            "cli_flag"
          ]
        },
        {
          "id": "f3-042",
          "task_id": "3.6",
          "signals": [
            "cli_flag"
          ]
        },
        {
          "id": "f4-004",
          "task_id": "4.5",
          "signals": [
            "operational_limit"
          ]
        },
        {
          "id": "f4-009",
          "task_id": "4.3",
          "signals": [
            "api_field"
          ]
        },
        {
          "id": "f4-031",
          "task_id": "4.3",
          "signals": [
            "api_field"
          ]
        },
        {
          "id": "f4-090",
          "task_id": "4.3",
          "signals": [
            "api_field"
          ]
        },
        {
          "id": "f4-093",
          "task_id": "4.5",
          "signals": [
            "operational_limit"
          ]
        }
      ]
    },
    "professional": {
      "critical_count": 0,
      "review_count": 26,
      "critical": [],
      "review": [
        {
          "id": "p2-010",
          "task_id": "2.4",
          "signals": [
            "api_field"
          ]
        },
        {
          "id": "p2-017",
          "task_id": "2.4",
          "signals": [
            "api_field"
          ]
        },
        {
          "id": "p2-032",
          "task_id": "2.4",
          "signals": [
            "api_field"
          ]
        },
        {
          "id": "p2-042",
          "task_id": "2.5",
          "signals": [
            "api_field"
          ]
        },
        {
          "id": "p3-004",
          "task_id": "3.2",
          "signals": [
            "api_field"
          ]
        },
        {
          "id": "p3-007",
          "task_id": "3.1",
          "signals": [
            "api_field"
          ]
        },
        {
          "id": "p3-014",
          "task_id": "3.4",
          "signals": [
            "env_var"
          ]
        },
        {
          "id": "p3-027",
          "task_id": "3.8",
          "signals": [
            "api_field"
          ]
        },
        {
          "id": "p3-042",
          "task_id": "3.4",
          "signals": [
            "env_var"
          ]
        },
        {
          "id": "p3-055",
          "task_id": "3.5",
          "signals": [
            "operational_limit"
          ]
        },
        {
          "id": "p3-068",
          "task_id": "3.1",
          "signals": [
            "api_field"
          ]
        },
        {
          "id": "p3-084",
          "task_id": "3.7",
          "signals": [
            "api_field"
          ]
        },
        {
          "id": "p4-016",
          "task_id": "4.5",
          "signals": [
            "api_field"
          ]
        },
        {
          "id": "p4-020",
          "task_id": "4.6",
          "signals": [
            "env_var"
          ]
        },
        {
          "id": "p4-030",
          "task_id": "4.6",
          "signals": [
            "env_var"
          ]
        },
        {
          "id": "p4-032",
          "task_id": "4.6",
          "signals": [
            "env_var"
          ]
        },
        {
          "id": "p4-039",
          "task_id": "4.5",
          "signals": [
            "operational_limit"
          ]
        },
        {
          "id": "p4-060",
          "task_id": "4.6",
          "signals": [
            "env_var"
          ]
        },
        {
          "id": "p5-003",
          "task_id": "5.3",
          "signals": [
            "api_field"
          ]
        },
        {
          "id": "p5-012",
          "task_id": "5.3",
          "signals": [
            "api_field"
          ]
        },
        {
          "id": "p5-018",
          "task_id": "5.3",
          "signals": [
            "api_field"
          ]
        },
        {
          "id": "p6-024",
          "task_id": "6.2",
          "signals": [
            "operational_limit"
          ]
        },
        {
          "id": "p7-004",
          "task_id": "7.2",
          "signals": [
            "cli_flag"
          ]
        },
        {
          "id": "p7-005",
          "task_id": "7.3",
          "signals": [
            "env_var"
          ]
        },
        {
          "id": "p7-020",
          "task_id": "7.3",
          "signals": [
            "cli_flag"
          ]
        },
        {
          "id": "p7-022",
          "task_id": "7.1",
          "signals": [
            "cli_flag"
          ]
        }
      ],
      "review_sample": [
        {
          "id": "p2-010",
          "task_id": "2.4",
          "signals": [
            "api_field"
          ]
        },
        {
          "id": "p2-017",
          "task_id": "2.4",
          "signals": [
            "api_field"
          ]
        },
        {
          "id": "p2-032",
          "task_id": "2.4",
          "signals": [
            "api_field"
          ]
        },
        {
          "id": "p2-042",
          "task_id": "2.5",
          "signals": [
            "api_field"
          ]
        },
        {
          "id": "p3-004",
          "task_id": "3.2",
          "signals": [
            "api_field"
          ]
        },
        {
          "id": "p3-007",
          "task_id": "3.1",
          "signals": [
            "api_field"
          ]
        },
        {
          "id": "p3-014",
          "task_id": "3.4",
          "signals": [
            "env_var"
          ]
        },
        {
          "id": "p3-027",
          "task_id": "3.8",
          "signals": [
            "api_field"
          ]
        },
        {
          "id": "p3-042",
          "task_id": "3.4",
          "signals": [
            "env_var"
          ]
        },
        {
          "id": "p3-055",
          "task_id": "3.5",
          "signals": [
            "operational_limit"
          ]
        },
        {
          "id": "p3-068",
          "task_id": "3.1",
          "signals": [
            "api_field"
          ]
        },
        {
          "id": "p3-084",
          "task_id": "3.7",
          "signals": [
            "api_field"
          ]
        },
        {
          "id": "p4-016",
          "task_id": "4.5",
          "signals": [
            "api_field"
          ]
        },
        {
          "id": "p4-020",
          "task_id": "4.6",
          "signals": [
            "env_var"
          ]
        },
        {
          "id": "p4-030",
          "task_id": "4.6",
          "signals": [
            "env_var"
          ]
        },
        {
          "id": "p4-032",
          "task_id": "4.6",
          "signals": [
            "env_var"
          ]
        },
        {
          "id": "p4-039",
          "task_id": "4.5",
          "signals": [
            "operational_limit"
          ]
        },
        {
          "id": "p4-060",
          "task_id": "4.6",
          "signals": [
            "env_var"
          ]
        },
        {
          "id": "p5-003",
          "task_id": "5.3",
          "signals": [
            "api_field"
          ]
        },
        {
          "id": "p5-012",
          "task_id": "5.3",
          "signals": [
            "api_field"
          ]
        },
        {
          "id": "p5-018",
          "task_id": "5.3",
          "signals": [
            "api_field"
          ]
        },
        {
          "id": "p6-024",
          "task_id": "6.2",
          "signals": [
            "operational_limit"
          ]
        },
        {
          "id": "p7-004",
          "task_id": "7.2",
          "signals": [
            "cli_flag"
          ]
        },
        {
          "id": "p7-005",
          "task_id": "7.3",
          "signals": [
            "env_var"
          ]
        },
        {
          "id": "p7-020",
          "task_id": "7.3",
          "signals": [
            "cli_flag"
          ]
        }
      ]
    }
  },
  "question_evidence": {
    "required": 42,
    "covered": 42,
    "missing": [],
    "invalid": [],
    "extra": []
  }
}
~~~
