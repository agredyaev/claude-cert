# 08-skill-transfer

**Status:** PASS

Scenario judgment, decision-operator coverage in training/readiness, official Foundation case transfer, hands-on labs, and Professional end-to-end architecture transfer.

## Findings

- None.

## Metrics

~~~json
{
  "foundation": {
    "scenario_pct": 100.0,
    "decision_stem_pct": 98.4,
    "operator_counts": {
      "before_after": 77,
      "first_next": 42,
      "best_most": 103,
      "minimum_change": 14,
      "tradeoff": 18,
      "root_cause": 9
    },
    "operator_floors": {
      "first_next": 20,
      "root_cause": 8,
      "minimum_change": 8
    },
    "operator_categories_present": 6,
    "heldout_operator_coverage": {
      "a": {
        "operator_counts": {
          "before_after": 12,
          "first_next": 6,
          "best_most": 16,
          "minimum_change": 4,
          "tradeoff": 3
        },
        "operator_categories_present": 5,
        "root_or_minimum_count": 4,
        "floors": {
          "first_next": 4,
          "before_after": 8,
          "root_or_minimum": 3,
          "categories_present": 4
        }
      },
      "b": {
        "operator_counts": {
          "tradeoff": 4,
          "before_after": 20,
          "best_most": 19,
          "first_next": 10,
          "root_cause": 1,
          "minimum_change": 2
        },
        "operator_categories_present": 6,
        "root_or_minimum_count": 3,
        "floors": {
          "first_next": 4,
          "before_after": 8,
          "root_or_minimum": 3,
          "categories_present": 4
        }
      },
      "c": {
        "operator_counts": {
          "first_next": 11,
          "best_most": 19,
          "before_after": 18,
          "tradeoff": 4,
          "minimum_change": 4,
          "root_cause": 2
        },
        "operator_categories_present": 6,
        "root_or_minimum_count": 6,
        "floors": {
          "first_next": 4,
          "before_after": 8,
          "root_or_minimum": 3,
          "categories_present": 4
        }
      }
    }
  },
  "professional": {
    "scenario_pct": 99.7,
    "decision_stem_pct": 100.0,
    "operator_counts": {
      "best_most": 111,
      "tradeoff": 79,
      "before_after": 84,
      "minimum_change": 11,
      "first_next": 29,
      "root_cause": 8
    },
    "operator_floors": {
      "first_next": 20,
      "root_cause": 8,
      "minimum_change": 8
    },
    "operator_categories_present": 6,
    "heldout_operator_coverage": {
      "a": {
        "operator_counts": {
          "best_most": 17,
          "tradeoff": 20,
          "first_next": 7,
          "minimum_change": 7,
          "before_after": 13,
          "root_cause": 4
        },
        "operator_categories_present": 6,
        "root_or_minimum_count": 11,
        "floors": {
          "first_next": 4,
          "before_after": 8,
          "root_or_minimum": 3,
          "categories_present": 4
        }
      },
      "b": {
        "operator_counts": {
          "minimum_change": 2,
          "best_most": 26,
          "before_after": 12,
          "root_cause": 1,
          "tradeoff": 20,
          "first_next": 8
        },
        "operator_categories_present": 6,
        "root_or_minimum_count": 3,
        "floors": {
          "first_next": 4,
          "before_after": 8,
          "root_or_minimum": 3,
          "categories_present": 4
        }
      }
    }
  },
  "hands_on_lab_markers_present": 4,
  "foundation_scenario_families": 6,
  "foundation_open_case_tasks": 18,
  "professional_capstone_artifacts": 9,
  "professional_capstone_stress_tests": 5
}
~~~
