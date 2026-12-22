# 10-learning-methodology

**Status:** PASS

Checks the learner route: diagnostic targeting, acquisition mastery, spaced retention, interleaving, transfer evidence, remediation-gated held-out readiness, and training-only UX.

## Findings

- None.

## Metrics

~~~json
{
  "foundation_sequence": [
    "Diagnostic",
    "Study",
    "Retrieval",
    "Scenario transfer",
    "Hands-on",
    "Spaced review",
    "Full mock",
    "Held-out readiness",
    "Evidence"
  ],
  "professional_sequence": [
    "Diagnostic",
    "Study",
    "Retrieval",
    "Capstone",
    "Spaced review",
    "Full mock",
    "Held-out readiness",
    "Evidence"
  ],
  "readiness": {
    "foundation_forms": {
      "a": {
        "items": 60,
        "multiple_response": 3,
        "objectives": 30
      },
      "b": {
        "items": 60,
        "multiple_response": 3,
        "objectives": 30
      },
      "c": {
        "items": 60,
        "multiple_response": 3,
        "objectives": 30
      }
    },
    "foundation_training_remaining": 305,
    "professional_forms": {
      "a": {
        "items": 63,
        "multiple_response": 14,
        "objectives": 38
      },
      "b": {
        "items": 63,
        "multiple_response": 17,
        "objectives": 38
      }
    },
    "professional_training_remaining": 299,
    "professional_training_min_per_objective": 6
  },
  "runtime_route_order": {
    "foundation": {
      "ok": true,
      "positions": [
        13794,
        15462,
        16027,
        16884,
        18382,
        18807,
        19201,
        19851,
        22063
      ]
    },
    "professional": {
      "ok": true,
      "positions": [
        12054,
        12518,
        13031,
        13910,
        15373,
        15782,
        16326,
        18480
      ]
    }
  },
  "full_mock_format": {
    "foundation_full_mock_items": 60,
    "professional_full_mock_items": 63
  },
  "critical_launch_checks": {
    "fresh_preset_parsed": true,
    "fresh_preset_bypasses_saved_attempt": true,
    "due_review_links_force_fresh_attempt": true,
    "diagnostic_links_force_fresh_attempt": true,
    "full_mock_links_force_fresh_attempt": true
  },
  "retention_route": {
    "objective_mastery_distinct_items": 3,
    "baseline_diagnostic_counts_toward_mastery": false,
    "baseline_diagnostic_creates_weak_spot_debt": false,
    "baseline_diagnostic_routes_at_task_level": true,
    "diagnostic_weak_tasks_persist_until_mastery": true,
    "coverage_prioritized_by_remaining_blueprint_value": true,
    "foundation_domain_weights": [
      27,
      18,
      20,
      20,
      15
    ],
    "professional_domain_weights": [
      17,
      13,
      19,
      16,
      14,
      14,
      7
    ],
    "weak_spot_review_intervals_days": [
      1,
      3,
      7
    ],
    "low_confidence_correct_schedules_review": true,
    "high_confidence_wrong_prioritized": true,
    "mixed_attempts_interleaved_across_domains": true,
    "failed_readiness_requires_remediation_before_next_form": true,
    "due_reviews_block_readiness_claim": true,
    "prior_weak_answers_require_one_delayed_retrieval": true,
    "full_1_3_7_cycle_does_not_block_fast_path": true,
    "passed_full_mock_required_before_heldout": true,
    "failed_full_mock_requires_remediation_then_retry": true,
    "mock_and_heldout_results_include_task_scores": true,
    "mock_remediation_scoped_to_weakest_objective": true,
    "failed_mock_objective_preempts_general_coverage": true,
    "heldout_remediation_scoped_to_weakest_objective": true,
    "legacy_results_fall_back_to_weakest_domain": true,
    "task_level_decision_map": true,
    "targeted_remediation_uses_rule_hinge_failure_mode": true,
    "weakest_domain_routes_to_specific_task": true,
    "primary_reasoning_only_in_task_remediation": true,
    "max_primary_rules_per_task": 4,
    "max_primary_traps_per_task": 4,
    "primary_reasoning_cognitive_load_ceiling": 4
  },
  "non_training_hits": []
}
~~~
