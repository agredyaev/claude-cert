# 05-key-defensibility

**Status:** PASS

Answer-key integrity, current-document freshness, and limits on brittle implementation recall.

## Findings

- None.

## Metrics

~~~json
{
  "structural_errors": 0,
  "sensitive_term_occurrences": {
    "updatedToolOutput": 13,
    "updatedMCPToolOutput": 6,
    ".claude/commands/": 5,
    "allowedTools": 48,
    "bypassPermissions": 54,
    "Message Batches API": 41,
    "--resume": 8,
    "--bare": 6,
    "fork_session": 11,
    "tool_choice": 57,
    "Agent tool": 22
  },
  "current_docs_review": true,
  "missing_review_markers": [],
  "source_matrix": true,
  "source_matrix_missing": [],
  "non_official_sources": [],
  "stale_hits": {},
  "volatile_claims": {
    "foundation": {
      "total_scored_questions": 485,
      "training_questions": 305,
      "held_out_questions": 180,
      "critical_count": 0,
      "review_count": 22,
      "review_share": 0.0454,
      "training_review_count": 9,
      "training_review_share": 0.0295,
      "held_out_review_count": 13,
      "held_out_review_share": 0.0722,
      "internal_review_share_ceiling": 0.1,
      "critical": [],
      "review": [
        {
          "id": "f1-001",
          "task_id": "1.5",
          "signals": [
            "api_field"
          ],
          "split": "held_out"
        },
        {
          "id": "f1-004",
          "task_id": "1.5",
          "signals": [
            "api_field"
          ],
          "split": "training"
        },
        {
          "id": "f1-056",
          "task_id": "1.1",
          "signals": [
            "api_field"
          ],
          "split": "training"
        },
        {
          "id": "f1-057",
          "task_id": "1.3",
          "signals": [
            "api_field"
          ],
          "split": "training"
        },
        {
          "id": "f1-078",
          "task_id": "1.5",
          "signals": [
            "api_field"
          ],
          "split": "held_out"
        },
        {
          "id": "f1-085",
          "task_id": "1.7",
          "signals": [
            "cli_flag"
          ],
          "split": "held_out"
        },
        {
          "id": "f1-109",
          "task_id": "1.1",
          "signals": [
            "api_field"
          ],
          "split": "held_out"
        },
        {
          "id": "f2-034",
          "task_id": "2.3",
          "signals": [
            "api_field"
          ],
          "split": "training"
        },
        {
          "id": "f2-037",
          "task_id": "2.3",
          "signals": [
            "api_field"
          ],
          "split": "held_out"
        },
        {
          "id": "f2-056",
          "task_id": "2.3",
          "signals": [
            "api_field"
          ],
          "split": "held_out"
        },
        {
          "id": "f2-073",
          "task_id": "2.4",
          "signals": [
            "env_var"
          ],
          "split": "held_out"
        },
        {
          "id": "f3-003",
          "task_id": "3.3",
          "signals": [
            "product_setting"
          ],
          "split": "held_out"
        },
        {
          "id": "f3-014",
          "task_id": "3.1",
          "signals": [
            "product_setting"
          ],
          "split": "training"
        },
        {
          "id": "f3-022",
          "task_id": "3.6",
          "signals": [
            "cli_flag"
          ],
          "split": "training"
        },
        {
          "id": "f3-033",
          "task_id": "3.6",
          "signals": [
            "cli_flag"
          ],
          "split": "training"
        },
        {
          "id": "f3-042",
          "task_id": "3.6",
          "signals": [
            "cli_flag"
          ],
          "split": "training"
        },
        {
          "id": "f3-095",
          "task_id": "3.6",
          "signals": [
            "cli_flag"
          ],
          "split": "held_out"
        },
        {
          "id": "f4-001",
          "task_id": "4.3",
          "signals": [
            "api_field"
          ],
          "split": "held_out"
        },
        {
          "id": "f4-024",
          "task_id": "4.3",
          "signals": [
            "api_field"
          ],
          "split": "held_out"
        },
        {
          "id": "f4-044",
          "task_id": "4.5",
          "signals": [
            "operational_limit"
          ],
          "split": "held_out"
        },
        {
          "id": "f4-071",
          "task_id": "4.5",
          "signals": [
            "operational_limit"
          ],
          "split": "training"
        },
        {
          "id": "f4-088",
          "task_id": "4.5",
          "signals": [
            "operational_limit"
          ],
          "split": "held_out"
        }
      ],
      "review_sample": [
        {
          "id": "f1-001",
          "task_id": "1.5",
          "signals": [
            "api_field"
          ],
          "split": "held_out"
        },
        {
          "id": "f1-004",
          "task_id": "1.5",
          "signals": [
            "api_field"
          ],
          "split": "training"
        },
        {
          "id": "f1-056",
          "task_id": "1.1",
          "signals": [
            "api_field"
          ],
          "split": "training"
        },
        {
          "id": "f1-057",
          "task_id": "1.3",
          "signals": [
            "api_field"
          ],
          "split": "training"
        },
        {
          "id": "f1-078",
          "task_id": "1.5",
          "signals": [
            "api_field"
          ],
          "split": "held_out"
        },
        {
          "id": "f1-085",
          "task_id": "1.7",
          "signals": [
            "cli_flag"
          ],
          "split": "held_out"
        },
        {
          "id": "f1-109",
          "task_id": "1.1",
          "signals": [
            "api_field"
          ],
          "split": "held_out"
        },
        {
          "id": "f2-034",
          "task_id": "2.3",
          "signals": [
            "api_field"
          ],
          "split": "training"
        },
        {
          "id": "f2-037",
          "task_id": "2.3",
          "signals": [
            "api_field"
          ],
          "split": "held_out"
        },
        {
          "id": "f2-056",
          "task_id": "2.3",
          "signals": [
            "api_field"
          ],
          "split": "held_out"
        },
        {
          "id": "f2-073",
          "task_id": "2.4",
          "signals": [
            "env_var"
          ],
          "split": "held_out"
        },
        {
          "id": "f3-003",
          "task_id": "3.3",
          "signals": [
            "product_setting"
          ],
          "split": "held_out"
        },
        {
          "id": "f3-014",
          "task_id": "3.1",
          "signals": [
            "product_setting"
          ],
          "split": "training"
        },
        {
          "id": "f3-022",
          "task_id": "3.6",
          "signals": [
            "cli_flag"
          ],
          "split": "training"
        },
        {
          "id": "f3-033",
          "task_id": "3.6",
          "signals": [
            "cli_flag"
          ],
          "split": "training"
        },
        {
          "id": "f3-042",
          "task_id": "3.6",
          "signals": [
            "cli_flag"
          ],
          "split": "training"
        },
        {
          "id": "f3-095",
          "task_id": "3.6",
          "signals": [
            "cli_flag"
          ],
          "split": "held_out"
        },
        {
          "id": "f4-001",
          "task_id": "4.3",
          "signals": [
            "api_field"
          ],
          "split": "held_out"
        },
        {
          "id": "f4-024",
          "task_id": "4.3",
          "signals": [
            "api_field"
          ],
          "split": "held_out"
        },
        {
          "id": "f4-044",
          "task_id": "4.5",
          "signals": [
            "operational_limit"
          ],
          "split": "held_out"
        },
        {
          "id": "f4-071",
          "task_id": "4.5",
          "signals": [
            "operational_limit"
          ],
          "split": "training"
        },
        {
          "id": "f4-088",
          "task_id": "4.5",
          "signals": [
            "operational_limit"
          ],
          "split": "held_out"
        }
      ]
    },
    "professional": {
      "total_scored_questions": 425,
      "training_questions": 299,
      "held_out_questions": 126,
      "critical_count": 0,
      "review_count": 27,
      "review_share": 0.0635,
      "training_review_count": 18,
      "training_review_share": 0.0602,
      "held_out_review_count": 9,
      "held_out_review_share": 0.0714,
      "internal_review_share_ceiling": 0.1,
      "critical": [],
      "review": [
        {
          "id": "p1-017",
          "task_id": "1.6",
          "signals": [
            "operational_limit"
          ],
          "split": "training"
        },
        {
          "id": "p2-010",
          "task_id": "2.4",
          "signals": [
            "api_field"
          ],
          "split": "training"
        },
        {
          "id": "p2-018",
          "task_id": "2.5",
          "signals": [
            "operational_limit"
          ],
          "split": "held_out"
        },
        {
          "id": "p2-032",
          "task_id": "2.4",
          "signals": [
            "api_field"
          ],
          "split": "training"
        },
        {
          "id": "p2-042",
          "task_id": "2.5",
          "signals": [
            "api_field"
          ],
          "split": "training"
        },
        {
          "id": "p3-004",
          "task_id": "3.2",
          "signals": [
            "api_field"
          ],
          "split": "training"
        },
        {
          "id": "p3-006",
          "task_id": "3.4",
          "signals": [
            "env_var"
          ],
          "split": "held_out"
        },
        {
          "id": "p3-014",
          "task_id": "3.4",
          "signals": [
            "env_var"
          ],
          "split": "training"
        },
        {
          "id": "p3-027",
          "task_id": "3.8",
          "signals": [
            "api_field"
          ],
          "split": "training"
        },
        {
          "id": "p3-029",
          "task_id": "3.1",
          "signals": [
            "api_field"
          ],
          "split": "held_out"
        },
        {
          "id": "p3-037",
          "task_id": "3.8",
          "signals": [
            "api_field"
          ],
          "split": "training"
        },
        {
          "id": "p3-055",
          "task_id": "3.5",
          "signals": [
            "operational_limit"
          ],
          "split": "training"
        },
        {
          "id": "p3-062",
          "task_id": "3.4",
          "signals": [
            "env_var"
          ],
          "split": "held_out"
        },
        {
          "id": "p3-084",
          "task_id": "3.7",
          "signals": [
            "api_field"
          ],
          "split": "training"
        },
        {
          "id": "p4-016",
          "task_id": "4.5",
          "signals": [
            "api_field"
          ],
          "split": "training"
        },
        {
          "id": "p4-026",
          "task_id": "4.5",
          "signals": [
            "versioned_model"
          ],
          "split": "training"
        },
        {
          "id": "p4-027",
          "task_id": "4.5",
          "signals": [
            "api_field"
          ],
          "split": "held_out"
        },
        {
          "id": "p4-060",
          "task_id": "4.6",
          "signals": [
            "env_var"
          ],
          "split": "training"
        },
        {
          "id": "p4-069",
          "task_id": "4.5",
          "signals": [
            "operational_limit"
          ],
          "split": "held_out"
        },
        {
          "id": "p5-003",
          "task_id": "5.3",
          "signals": [
            "api_field"
          ],
          "split": "training"
        },
        {
          "id": "p5-018",
          "task_id": "5.3",
          "signals": [
            "api_field"
          ],
          "split": "training"
        },
        {
          "id": "p5-055",
          "task_id": "5.3",
          "signals": [
            "product_setting"
          ],
          "split": "held_out"
        },
        {
          "id": "p6-024",
          "task_id": "6.2",
          "signals": [
            "operational_limit"
          ],
          "split": "training"
        },
        {
          "id": "p6-036",
          "task_id": "6.4",
          "signals": [
            "product_setting"
          ],
          "split": "held_out"
        },
        {
          "id": "p7-004",
          "task_id": "7.2",
          "signals": [
            "cli_flag"
          ],
          "split": "training"
        },
        {
          "id": "p7-025",
          "task_id": "7.2",
          "signals": [
            "api_field"
          ],
          "split": "training"
        },
        {
          "id": "p7-028",
          "task_id": "7.2",
          "signals": [
            "product_setting"
          ],
          "split": "held_out"
        }
      ],
      "review_sample": [
        {
          "id": "p1-017",
          "task_id": "1.6",
          "signals": [
            "operational_limit"
          ],
          "split": "training"
        },
        {
          "id": "p2-010",
          "task_id": "2.4",
          "signals": [
            "api_field"
          ],
          "split": "training"
        },
        {
          "id": "p2-018",
          "task_id": "2.5",
          "signals": [
            "operational_limit"
          ],
          "split": "held_out"
        },
        {
          "id": "p2-032",
          "task_id": "2.4",
          "signals": [
            "api_field"
          ],
          "split": "training"
        },
        {
          "id": "p2-042",
          "task_id": "2.5",
          "signals": [
            "api_field"
          ],
          "split": "training"
        },
        {
          "id": "p3-004",
          "task_id": "3.2",
          "signals": [
            "api_field"
          ],
          "split": "training"
        },
        {
          "id": "p3-006",
          "task_id": "3.4",
          "signals": [
            "env_var"
          ],
          "split": "held_out"
        },
        {
          "id": "p3-014",
          "task_id": "3.4",
          "signals": [
            "env_var"
          ],
          "split": "training"
        },
        {
          "id": "p3-027",
          "task_id": "3.8",
          "signals": [
            "api_field"
          ],
          "split": "training"
        },
        {
          "id": "p3-029",
          "task_id": "3.1",
          "signals": [
            "api_field"
          ],
          "split": "held_out"
        },
        {
          "id": "p3-037",
          "task_id": "3.8",
          "signals": [
            "api_field"
          ],
          "split": "training"
        },
        {
          "id": "p3-055",
          "task_id": "3.5",
          "signals": [
            "operational_limit"
          ],
          "split": "training"
        },
        {
          "id": "p3-062",
          "task_id": "3.4",
          "signals": [
            "env_var"
          ],
          "split": "held_out"
        },
        {
          "id": "p3-084",
          "task_id": "3.7",
          "signals": [
            "api_field"
          ],
          "split": "training"
        },
        {
          "id": "p4-016",
          "task_id": "4.5",
          "signals": [
            "api_field"
          ],
          "split": "training"
        },
        {
          "id": "p4-026",
          "task_id": "4.5",
          "signals": [
            "versioned_model"
          ],
          "split": "training"
        },
        {
          "id": "p4-027",
          "task_id": "4.5",
          "signals": [
            "api_field"
          ],
          "split": "held_out"
        },
        {
          "id": "p4-060",
          "task_id": "4.6",
          "signals": [
            "env_var"
          ],
          "split": "training"
        },
        {
          "id": "p4-069",
          "task_id": "4.5",
          "signals": [
            "operational_limit"
          ],
          "split": "held_out"
        },
        {
          "id": "p5-003",
          "task_id": "5.3",
          "signals": [
            "api_field"
          ],
          "split": "training"
        },
        {
          "id": "p5-018",
          "task_id": "5.3",
          "signals": [
            "api_field"
          ],
          "split": "training"
        },
        {
          "id": "p5-055",
          "task_id": "5.3",
          "signals": [
            "product_setting"
          ],
          "split": "held_out"
        },
        {
          "id": "p6-024",
          "task_id": "6.2",
          "signals": [
            "operational_limit"
          ],
          "split": "training"
        },
        {
          "id": "p6-036",
          "task_id": "6.4",
          "signals": [
            "product_setting"
          ],
          "split": "held_out"
        },
        {
          "id": "p7-004",
          "task_id": "7.2",
          "signals": [
            "cli_flag"
          ],
          "split": "training"
        },
        {
          "id": "p7-025",
          "task_id": "7.2",
          "signals": [
            "api_field"
          ],
          "split": "training"
        },
        {
          "id": "p7-028",
          "task_id": "7.2",
          "signals": [
            "product_setting"
          ],
          "split": "held_out"
        }
      ]
    }
  },
  "question_evidence": {
    "required": 49,
    "covered": 49,
    "missing": [],
    "invalid": [],
    "extra": [],
    "critical_required": 0,
    "critical_covered": 0
  },
  "product_recall": {
    "foundation": {
      "implementation_specific_count": 15,
      "implementation_specific_share": 0.0492,
      "implementation_specific_share_ceiling": 0.05,
      "implementation_specific_sample": [
        "f2-034",
        "f2-068",
        "f3-011",
        "f3-014",
        "f3-022",
        "f3-032",
        "f3-033",
        "f3-034",
        "f3-042",
        "f3-054",
        "f3-063",
        "f3-068",
        "f3-071",
        "f3-097",
        "mr3-001"
      ],
      "exact_recall_count": 1,
      "exact_recall_share": 0.0033,
      "exact_recall_share_ceiling": 0.01,
      "exact_recall_items": [
        "f3-014"
      ],
      "heldout_forms": {
        "a": {
          "items": 60,
          "implementation_specific_count": 3,
          "implementation_specific_share": 0.05,
          "implementation_specific_share_ceiling": 0.1,
          "implementation_specific_items": [
            "f3-047",
            "f3-003",
            "f4-001"
          ],
          "exact_recall_count": 1,
          "exact_recall_share": 0.0167,
          "exact_recall_share_ceiling": 0.02,
          "exact_recall_items": [
            "f3-003"
          ]
        },
        "b": {
          "items": 60,
          "implementation_specific_count": 3,
          "implementation_specific_share": 0.05,
          "implementation_specific_share_ceiling": 0.1,
          "implementation_specific_items": [
            "f1-085",
            "f3-095",
            "f4-024"
          ],
          "exact_recall_count": 1,
          "exact_recall_share": 0.0167,
          "exact_recall_share_ceiling": 0.02,
          "exact_recall_items": [
            "f4-024"
          ]
        },
        "c": {
          "items": 60,
          "implementation_specific_count": 5,
          "implementation_specific_share": 0.0833,
          "implementation_specific_share_ceiling": 0.1,
          "implementation_specific_items": [
            "f2-073",
            "f2-037",
            "f2-056",
            "f3-070",
            "f3-018"
          ],
          "exact_recall_count": 1,
          "exact_recall_share": 0.0167,
          "exact_recall_share_ceiling": 0.02,
          "exact_recall_items": [
            "f2-037"
          ]
        }
      },
      "heldout_implementation_specific_share_ceiling": 0.1,
      "heldout_exact_recall_share_ceiling": 0.02
    },
    "professional": {
      "implementation_specific_count": 14,
      "implementation_specific_share": 0.0468,
      "implementation_specific_share_ceiling": 0.05,
      "implementation_specific_sample": [
        "p2-004",
        "p2-042",
        "p3-014",
        "p4-004",
        "p4-033",
        "p4-060",
        "p4-067",
        "p5-007",
        "p5-009",
        "p7-004",
        "p7-007",
        "p7-011",
        "p7-013",
        "p7-017"
      ],
      "exact_recall_count": 1,
      "exact_recall_share": 0.0033,
      "exact_recall_share_ceiling": 0.01,
      "exact_recall_items": [
        "p4-060"
      ],
      "heldout_forms": {
        "a": {
          "items": 63,
          "implementation_specific_count": 1,
          "implementation_specific_share": 0.0159,
          "implementation_specific_share_ceiling": 0.1,
          "implementation_specific_items": [
            "p3-006"
          ],
          "exact_recall_count": 0,
          "exact_recall_share": 0.0,
          "exact_recall_share_ceiling": 0.02,
          "exact_recall_items": []
        },
        "b": {
          "items": 63,
          "implementation_specific_count": 3,
          "implementation_specific_share": 0.0476,
          "implementation_specific_share_ceiling": 0.1,
          "implementation_specific_items": [
            "p3-062",
            "p3-069",
            "p4-068"
          ],
          "exact_recall_count": 0,
          "exact_recall_share": 0.0,
          "exact_recall_share_ceiling": 0.02,
          "exact_recall_items": []
        }
      },
      "heldout_implementation_specific_share_ceiling": 0.1,
      "heldout_exact_recall_share_ceiling": 0.02
    }
  }
}
~~~
