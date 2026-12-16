# 03-exam-format

**Status:** PASS

Question-format coverage, MC/MR practice floors, and readiness-form fidelity to official weights/tasks.

## Findings

- None.

## Metrics

~~~json
{
  "foundation_items": 305,
  "foundation_multi": 17,
  "foundation_multi_pct": 5.6,
  "foundation_multi_training_floor_pct": 5.0,
  "professional_items": 299,
  "professional_multi": 71,
  "professional_multi_pct": 23.7,
  "professional_multi_training_floor_pct": 10.0,
  "readiness_multiple_response": {
    "foundation": {
      "a": 3,
      "b": 3,
      "c": 3
    },
    "professional": {
      "a": 14,
      "b": 17
    }
  },
  "foundation_readiness_mr_floor": 3,
  "professional_readiness_mr_floor": 5,
  "mr_domain_coverage": {
    "foundation": {
      "training_domains": [
        "1",
        "2",
        "3",
        "4",
        "5"
      ],
      "training_domain_count": 5,
      "training_expected_domains": 5,
      "readiness_form_domains": {
        "a": [
          "1",
          "4"
        ],
        "b": [
          "2",
          "4",
          "5"
        ],
        "c": [
          "3",
          "4",
          "5"
        ]
      },
      "readiness_domain_floor": 2
    },
    "professional": {
      "training_domains": [
        "1",
        "2",
        "3",
        "4",
        "5",
        "6",
        "7"
      ],
      "training_domain_count": 7,
      "training_expected_domains": 7,
      "readiness_form_domains": {
        "a": [
          "1",
          "2",
          "3",
          "4",
          "5",
          "6",
          "7"
        ],
        "b": [
          "1",
          "2",
          "3",
          "4",
          "5",
          "6",
          "7"
        ]
      },
      "readiness_domain_floor": 4
    }
  },
  "readiness_blueprint_fidelity": {
    "foundation": {
      "a": {
        "items": 60,
        "expected_per_domain": {
          "1": 16,
          "2": 11,
          "3": 12,
          "4": 12,
          "5": 9
        },
        "actual_per_domain": {
          "1": 16,
          "2": 11,
          "3": 12,
          "4": 12,
          "5": 9
        },
        "domain_allocation_matches": true,
        "official_tasks_expected": 30,
        "official_tasks_covered": 30,
        "missing_official_tasks": []
      },
      "b": {
        "items": 60,
        "expected_per_domain": {
          "1": 16,
          "2": 11,
          "3": 12,
          "4": 12,
          "5": 9
        },
        "actual_per_domain": {
          "1": 16,
          "2": 11,
          "3": 12,
          "4": 12,
          "5": 9
        },
        "domain_allocation_matches": true,
        "official_tasks_expected": 30,
        "official_tasks_covered": 30,
        "missing_official_tasks": []
      },
      "c": {
        "items": 60,
        "expected_per_domain": {
          "1": 16,
          "2": 11,
          "3": 12,
          "4": 12,
          "5": 9
        },
        "actual_per_domain": {
          "1": 16,
          "2": 11,
          "3": 12,
          "4": 12,
          "5": 9
        },
        "domain_allocation_matches": true,
        "official_tasks_expected": 30,
        "official_tasks_covered": 30,
        "missing_official_tasks": []
      }
    },
    "professional": {
      "a": {
        "items": 63,
        "expected_per_domain": {
          "1": 11,
          "2": 8,
          "3": 12,
          "4": 10,
          "5": 9,
          "6": 9,
          "7": 4
        },
        "actual_per_domain": {
          "1": 11,
          "2": 8,
          "3": 12,
          "4": 10,
          "5": 9,
          "6": 9,
          "7": 4
        },
        "domain_allocation_matches": true,
        "official_tasks_expected": 38,
        "official_tasks_covered": 38,
        "missing_official_tasks": []
      },
      "b": {
        "items": 63,
        "expected_per_domain": {
          "1": 11,
          "2": 8,
          "3": 12,
          "4": 10,
          "5": 9,
          "6": 9,
          "7": 4
        },
        "actual_per_domain": {
          "1": 11,
          "2": 8,
          "3": 12,
          "4": 10,
          "5": 9,
          "6": 9,
          "7": 4
        },
        "domain_allocation_matches": true,
        "official_tasks_expected": 38,
        "official_tasks_covered": 38,
        "missing_official_tasks": []
      }
    }
  },
  "foundation_official_items": 60,
  "professional_official_items": 63
}
~~~
