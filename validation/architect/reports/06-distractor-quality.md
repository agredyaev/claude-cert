# 06-distractor-quality

**Status:** FAIL

Anti-slop and distractor gate across training and held-out readiness: answer cues, option-shape balance, and final-pair plausibility.

## Findings

- Professional readiness B: stem-overlap answer cue is 39.1%; ceiling 39%.

## Metrics

~~~json
{
  "foundation": {
    "single_answer_positions": {
      "A": 89,
      "B": 72,
      "D": 68,
      "C": 59
    },
    "max_position_deviation": 0.236,
    "multiple_response_items": 17,
    "multiple_response_select_sizes": {
      "2": 13,
      "3": 4
    },
    "multiple_response_correct_letter_counts": {
      "A": 8,
      "B": 8,
      "C": 8,
      "D": 7,
      "E": 7
    },
    "multiple_response_letter_opportunities": {
      "A": 17,
      "B": 17,
      "C": 17,
      "D": 17,
      "E": 17
    },
    "multiple_response_correct_letter_rates": {
      "A": 0.471,
      "B": 0.471,
      "C": 0.471,
      "D": 0.412,
      "E": 0.412
    },
    "multiple_response_letter_rate_spread": 0.059,
    "multiple_response_max_key_set_share": 0.118,
    "multiple_response_key_sets": {
      "AB": 2,
      "CD": 2,
      "AE": 2,
      "CE": 1,
      "BD": 1,
      "ABC": 1,
      "BC": 1,
      "ABD": 1,
      "DE": 1,
      "AC": 1,
      "BCE": 1,
      "BE": 1,
      "AD": 1,
      "CDE": 1
    },
    "multiple_response_position_spread_ceiling": 0.3,
    "multiple_response_key_set_share_ceiling": 0.3,
    "median_correct_wrong_length_ratio": 0.988,
    "duplicate_options": 0,
    "correct_unique_longest_rate": 0.222,
    "correct_unique_shortest_rate": 0.201,
    "longest_cue_items": [
      "f1-057",
      "f1-091",
      "f1-096",
      "f1-099",
      "f1-101",
      "f1-111",
      "f2-002",
      "f2-006",
      "f2-021",
      "f2-028",
      "f2-034",
      "f2-040",
      "f2-042",
      "f2-049",
      "f2-053",
      "f2-072",
      "f3-006",
      "f3-012",
      "f3-014",
      "f3-019",
      "f3-022",
      "f3-023",
      "f3-027",
      "f3-030",
      "f3-056",
      "f3-057",
      "f3-064",
      "f3-066",
      "f3-079",
      "f3-084",
      "f3-085",
      "f3-092",
      "f4-004",
      "f4-008",
      "f4-010",
      "f4-016",
      "f4-063",
      "f4-065",
      "f4-071",
      "f4-072",
      "f4-073",
      "f4-078",
      "f4-085",
      "f4-087",
      "f4-093",
      "f5-001",
      "f5-008",
      "f5-011",
      "f5-012",
      "f5-017",
      "f5-021",
      "f5-034",
      "f5-042",
      "f5-051",
      "f5-059",
      "f5-063",
      "f5-065",
      "f5-069",
      "f5-071",
      "f5-072"
    ],
    "shortest_cue_items": [
      "f1-003",
      "f1-004",
      "f1-008",
      "f1-009",
      "f1-011",
      "f1-012",
      "f1-017",
      "f1-031",
      "f1-033",
      "f1-034",
      "f1-037",
      "f1-038",
      "f1-043",
      "f1-047",
      "f1-071",
      "f1-082",
      "f1-086",
      "f1-089",
      "f1-090",
      "f1-110",
      "f2-012",
      "f2-013",
      "f2-015",
      "f2-016",
      "f2-018",
      "f2-039",
      "f2-045",
      "f2-050",
      "f2-054",
      "f2-057",
      "f2-075",
      "f3-013",
      "f3-020",
      "f3-035",
      "f3-048",
      "f3-059",
      "f3-065",
      "f3-083",
      "f3-088",
      "f4-002",
      "f4-012",
      "f4-014",
      "f4-027",
      "f4-028",
      "f4-032",
      "f4-059",
      "f4-064",
      "f4-070",
      "f4-080",
      "f4-084",
      "f4-090",
      "f5-010",
      "f5-029",
      "f5-030",
      "f5-044",
      "f5-060",
      "f5-067",
      "f5-080"
    ],
    "answer_position_length_cue_ceiling": 0.24,
    "correct_highest_stem_overlap_rate": 0.333,
    "stem_overlap_cue_items": [
      "f1-009",
      "f1-011",
      "f1-023",
      "f1-030",
      "f1-031",
      "f1-034",
      "f1-037",
      "f1-041",
      "f1-042",
      "f1-046",
      "f1-047",
      "f1-056",
      "f1-058",
      "f1-068",
      "f1-071",
      "f1-075",
      "f1-086",
      "f1-089",
      "f1-090",
      "f1-091",
      "f1-101",
      "f1-102",
      "f2-003",
      "f2-004",
      "f2-013",
      "f2-020",
      "f2-028",
      "f2-029",
      "f2-030",
      "f2-039",
      "f2-044",
      "f2-045",
      "f2-051",
      "f2-059",
      "f2-066",
      "f2-068",
      "f2-075",
      "f3-009",
      "f3-012",
      "f3-013",
      "f3-020",
      "f3-022",
      "f3-026",
      "f3-029",
      "f3-034",
      "f3-042",
      "f3-043",
      "f3-045",
      "f3-054",
      "f3-058",
      "f3-059",
      "f3-065",
      "f3-066",
      "f3-067",
      "f3-068",
      "f3-078",
      "f3-081",
      "f3-083",
      "f3-084",
      "f3-086",
      "f3-088",
      "f3-092",
      "f3-097",
      "f4-002",
      "f4-014",
      "f4-027",
      "f4-028",
      "f4-029",
      "f4-032",
      "f4-041",
      "f4-057",
      "f4-059",
      "f4-061",
      "f4-062",
      "f4-070",
      "f4-071",
      "f4-072",
      "f4-081",
      "f4-082",
      "f4-084"
    ],
    "stem_overlap_cue_ceiling": 0.35,
    "categorical_correct_rate": 0.132,
    "categorical_wrong_rate": 0.189,
    "categorical_wrong_minus_correct": 0.057,
    "categorical_gap_ceiling": 0.12,
    "cartoonish_wrong_rate": 0.069,
    "cartoonish_items": [
      "f1-012",
      "f1-017",
      "f1-039",
      "f1-042",
      "f1-054",
      "f1-056",
      "f1-064",
      "f1-068",
      "f1-086",
      "f1-093",
      "f1-094",
      "f1-103",
      "f2-006",
      "f2-012",
      "f2-017",
      "f2-018",
      "f2-020",
      "f2-023",
      "f2-027",
      "f2-047",
      "f2-049",
      "f2-050",
      "f2-072",
      "f3-009",
      "f3-010",
      "f3-011",
      "f3-027",
      "f3-043",
      "f3-063",
      "f3-068",
      "f3-077",
      "f3-081",
      "f3-083",
      "f3-087",
      "f4-002",
      "f4-004",
      "f4-014",
      "f4-025",
      "f4-029",
      "f4-035",
      "f4-045",
      "f4-065",
      "f4-070",
      "f4-073",
      "f4-081",
      "f4-093",
      "f5-011",
      "f5-017",
      "f5-021",
      "f5-022",
      "f5-029",
      "f5-031",
      "f5-052",
      "f5-055",
      "f5-060",
      "f5-063",
      "f5-074",
      "f5-081",
      "f5-084",
      "f5-094"
    ],
    "cartoonish_wrong_rate_ceiling": 0.09,
    "nearest_wrong_jaccard_median": 0.135,
    "weak_final_pair_rate_lt_0_10": 0.247,
    "weak_final_pair_rate_ceiling": 0.28,
    "weak_final_pair_items": [
      {
        "id": "f2-057",
        "task_id": "2.4",
        "nearest_wrong_jaccard": 0.031
      },
      {
        "id": "f5-042",
        "task_id": "5.4",
        "nearest_wrong_jaccard": 0.04
      },
      {
        "id": "f2-012",
        "task_id": "2.1",
        "nearest_wrong_jaccard": 0.042
      },
      {
        "id": "f1-090",
        "task_id": "1.7",
        "nearest_wrong_jaccard": 0.043
      },
      {
        "id": "f3-082",
        "task_id": "3.4",
        "nearest_wrong_jaccard": 0.043
      },
      {
        "id": "f5-012",
        "task_id": "5.2",
        "nearest_wrong_jaccard": 0.043
      },
      {
        "id": "f5-073",
        "task_id": "5.4",
        "nearest_wrong_jaccard": 0.043
      },
      {
        "id": "f5-001",
        "task_id": "5.2",
        "nearest_wrong_jaccard": 0.045
      },
      {
        "id": "f5-060",
        "task_id": "5.4",
        "nearest_wrong_jaccard": 0.045
      },
      {
        "id": "f2-027",
        "task_id": "2.1",
        "nearest_wrong_jaccard": 0.048
      },
      {
        "id": "f2-030",
        "task_id": "2.5",
        "nearest_wrong_jaccard": 0.048
      },
      {
        "id": "f5-015",
        "task_id": "5.6",
        "nearest_wrong_jaccard": 0.048
      },
      {
        "id": "f5-024",
        "task_id": "5.3",
        "nearest_wrong_jaccard": 0.048
      },
      {
        "id": "f5-062",
        "task_id": "5.3",
        "nearest_wrong_jaccard": 0.048
      },
      {
        "id": "f2-071",
        "task_id": "2.1",
        "nearest_wrong_jaccard": 0.05
      },
      {
        "id": "f4-034",
        "task_id": "4.2",
        "nearest_wrong_jaccard": 0.05
      },
      {
        "id": "f5-068",
        "task_id": "5.6",
        "nearest_wrong_jaccard": 0.05
      },
      {
        "id": "f5-002",
        "task_id": "5.6",
        "nearest_wrong_jaccard": 0.053
      },
      {
        "id": "f5-010",
        "task_id": "5.6",
        "nearest_wrong_jaccard": 0.053
      },
      {
        "id": "f5-017",
        "task_id": "5.5",
        "nearest_wrong_jaccard": 0.053
      },
      {
        "id": "f5-063",
        "task_id": "5.3",
        "nearest_wrong_jaccard": 0.056
      },
      {
        "id": "f5-013",
        "task_id": "5.1",
        "nearest_wrong_jaccard": 0.062
      },
      {
        "id": "f3-020",
        "task_id": "3.6",
        "nearest_wrong_jaccard": 0.065
      },
      {
        "id": "f5-021",
        "task_id": "5.1",
        "nearest_wrong_jaccard": 0.065
      },
      {
        "id": "f2-045",
        "task_id": "2.1",
        "nearest_wrong_jaccard": 0.067
      },
      {
        "id": "f1-039",
        "task_id": "1.6",
        "nearest_wrong_jaccard": 0.069
      },
      {
        "id": "f3-087",
        "task_id": "3.4",
        "nearest_wrong_jaccard": 0.069
      },
      {
        "id": "f3-085",
        "task_id": "3.4",
        "nearest_wrong_jaccard": 0.071
      },
      {
        "id": "f4-027",
        "task_id": "4.6",
        "nearest_wrong_jaccard": 0.071
      },
      {
        "id": "f2-006",
        "task_id": "2.1",
        "nearest_wrong_jaccard": 0.074
      }
    ],
    "surface_plausible_distractor_distribution": {
      "2": 70,
      "3": 218
    },
    "surface_plausible_ge_2_rate": 1.0,
    "surface_plausibility_internal_floor": 0.995,
    "low_surface_plausibility_items": [],
    "option_length_cv_median": 0.1,
    "option_length_cv_p90": 0.192,
    "surface_risk_top": [
      {
        "id": "f4-093",
        "task_id": "4.5",
        "score": 5.77
      },
      {
        "id": "f1-056",
        "task_id": "1.1",
        "score": 5.1
      },
      {
        "id": "f2-028",
        "task_id": "2.2",
        "score": 4.833
      },
      {
        "id": "f4-071",
        "task_id": "4.5",
        "score": 4.82
      },
      {
        "id": "f5-072",
        "task_id": "5.5",
        "score": 4.55
      },
      {
        "id": "f4-065",
        "task_id": "4.6",
        "score": 4.545
      },
      {
        "id": "f3-012",
        "task_id": "3.2",
        "score": 4.423
      },
      {
        "id": "f3-022",
        "task_id": "3.6",
        "score": 4.414
      },
      {
        "id": "f5-059",
        "task_id": "5.1",
        "score": 4.414
      },
      {
        "id": "f4-002",
        "task_id": "4.6",
        "score": 4.3
      },
      {
        "id": "f1-023",
        "task_id": "1.2",
        "score": 4.133
      },
      {
        "id": "f5-007",
        "task_id": "5.5",
        "score": 4.1
      },
      {
        "id": "f5-008",
        "task_id": "5.1",
        "score": 4.054
      },
      {
        "id": "f1-091",
        "task_id": "1.4",
        "score": 4.0
      },
      {
        "id": "f4-004",
        "task_id": "4.5",
        "score": 4.0
      },
      {
        "id": "f4-063",
        "task_id": "4.3",
        "score": 3.98
      },
      {
        "id": "f2-042",
        "task_id": "2.3",
        "score": 3.957
      },
      {
        "id": "f1-101",
        "task_id": "1.2",
        "score": 3.944
      },
      {
        "id": "f3-092",
        "task_id": "3.4",
        "score": 3.932
      },
      {
        "id": "f4-072",
        "task_id": "4.4",
        "score": 3.9
      }
    ],
    "explicit_giveaway_items": [],
    "heldout_form_quality": {
      "a": {
        "single_answer_items": 57,
        "correct_unique_longest_rate": 0.246,
        "correct_unique_shortest_rate": 0.175,
        "correct_highest_stem_overlap_rate": 0.281,
        "categorical_wrong_minus_correct": -0.012,
        "cartoonish_wrong_rate": 0.094,
        "weak_final_pair_rate_lt_0_10": 0.14,
        "surface_plausible_ge_2_rate": 1.0,
        "weak_final_pair_items": [
          {
            "id": "f1-048",
            "nearest_wrong_jaccard": 0.091
          },
          {
            "id": "f2-009",
            "nearest_wrong_jaccard": 0.091
          },
          {
            "id": "f4-083",
            "nearest_wrong_jaccard": 0.083
          },
          {
            "id": "f4-076",
            "nearest_wrong_jaccard": 0.087
          },
          {
            "id": "f4-068",
            "nearest_wrong_jaccard": 0.05
          },
          {
            "id": "f5-087",
            "nearest_wrong_jaccard": 0.077
          },
          {
            "id": "f5-005",
            "nearest_wrong_jaccard": 0.043
          },
          {
            "id": "f5-026",
            "nearest_wrong_jaccard": 0.091
          }
        ],
        "low_surface_plausibility_items": [],
        "cartoonish_items": [
          "f1-108",
          "f2-033",
          "f2-060",
          "f3-069",
          "f3-090",
          "f3-015",
          "f3-076",
          "f3-047",
          "f3-073",
          "f3-003",
          "f4-043",
          "f4-001",
          "f4-088",
          "f5-078",
          "f5-050",
          "f5-026"
        ],
        "stem_overlap_cue_items": [
          "f1-001",
          "f1-019",
          "f2-009",
          "f2-033",
          "f2-035",
          "f2-005",
          "f2-031",
          "f3-069",
          "f3-090",
          "f4-043",
          "f4-083",
          "f4-001",
          "f4-015",
          "f5-050",
          "f5-005",
          "f5-026"
        ],
        "length_cue_items": [
          "f1-055",
          "f1-062",
          "f1-002",
          "f1-076",
          "f1-027",
          "f1-078",
          "f1-065",
          "f2-009",
          "f2-067",
          "f2-005",
          "f2-060",
          "f2-031",
          "f3-090",
          "f3-015",
          "f4-030",
          "f4-066",
          "f4-043",
          "f4-001",
          "f4-088",
          "f4-068",
          "f5-078",
          "f5-050",
          "f5-026",
          "f5-056"
        ]
      },
      "b": {
        "single_answer_items": 57,
        "correct_unique_longest_rate": 0.211,
        "correct_unique_shortest_rate": 0.246,
        "correct_highest_stem_overlap_rate": 0.316,
        "categorical_wrong_minus_correct": 0.041,
        "cartoonish_wrong_rate": 0.07,
        "weak_final_pair_rate_lt_0_10": 0.281,
        "surface_plausible_ge_2_rate": 1.0,
        "weak_final_pair_items": [
          {
            "id": "f1-044",
            "nearest_wrong_jaccard": 0.097
          },
          {
            "id": "f1-021",
            "nearest_wrong_jaccard": 0.037
          },
          {
            "id": "f1-032",
            "nearest_wrong_jaccard": 0.086
          },
          {
            "id": "f1-106",
            "nearest_wrong_jaccard": 0.042
          },
          {
            "id": "f2-070",
            "nearest_wrong_jaccard": 0.053
          },
          {
            "id": "f2-055",
            "nearest_wrong_jaccard": 0.083
          },
          {
            "id": "f2-063",
            "nearest_wrong_jaccard": 0.045
          },
          {
            "id": "f3-008",
            "nearest_wrong_jaccard": 0.081
          },
          {
            "id": "f3-004",
            "nearest_wrong_jaccard": 0.083
          },
          {
            "id": "f3-091",
            "nearest_wrong_jaccard": 0.071
          },
          {
            "id": "f4-005",
            "nearest_wrong_jaccard": 0.095
          },
          {
            "id": "f4-049",
            "nearest_wrong_jaccard": 0.034
          },
          {
            "id": "f4-007",
            "nearest_wrong_jaccard": 0.098
          },
          {
            "id": "f4-033",
            "nearest_wrong_jaccard": 0.074
          },
          {
            "id": "f5-093",
            "nearest_wrong_jaccard": 0.045
          },
          {
            "id": "f5-037",
            "nearest_wrong_jaccard": 0.038
          }
        ],
        "low_surface_plausibility_items": [],
        "cartoonish_items": [
          "f1-095",
          "f1-021",
          "f2-048",
          "f2-007",
          "f3-046",
          "f3-095",
          "f3-004",
          "f3-041",
          "f4-049",
          "f4-026",
          "f5-079",
          "f5-075"
        ],
        "stem_overlap_cue_items": [
          "f1-095",
          "f1-109",
          "f1-107",
          "f1-025",
          "f1-010",
          "f1-106",
          "f2-070",
          "f2-063",
          "f2-074",
          "f3-089",
          "f3-024",
          "f3-040",
          "f3-093",
          "f3-041",
          "f4-051",
          "f4-005",
          "f5-027",
          "f5-076"
        ],
        "length_cue_items": [
          "f1-044",
          "f1-006",
          "f1-032",
          "f2-007",
          "f2-038",
          "f2-055",
          "f2-063",
          "f2-074",
          "f2-014",
          "f3-046",
          "f3-024",
          "f3-008",
          "f3-095",
          "f3-093",
          "f3-041",
          "f4-051",
          "f4-056",
          "f4-089",
          "f4-033",
          "f4-026",
          "f5-079",
          "f5-075",
          "f5-027",
          "f5-089",
          "f5-093",
          "f5-076"
        ]
      },
      "c": {
        "single_answer_items": 57,
        "correct_unique_longest_rate": 0.246,
        "correct_unique_shortest_rate": 0.246,
        "correct_highest_stem_overlap_rate": 0.368,
        "categorical_wrong_minus_correct": 0.047,
        "cartoonish_wrong_rate": 0.094,
        "weak_final_pair_rate_lt_0_10": 0.246,
        "surface_plausible_ge_2_rate": 1.0,
        "weak_final_pair_items": [
          {
            "id": "f1-060",
            "nearest_wrong_jaccard": 0.048
          },
          {
            "id": "f1-079",
            "nearest_wrong_jaccard": 0.074
          },
          {
            "id": "f1-067",
            "nearest_wrong_jaccard": 0.095
          },
          {
            "id": "f1-035",
            "nearest_wrong_jaccard": 0.042
          },
          {
            "id": "f2-019",
            "nearest_wrong_jaccard": 0.069
          },
          {
            "id": "f2-010",
            "nearest_wrong_jaccard": 0.083
          },
          {
            "id": "f3-044",
            "nearest_wrong_jaccard": 0.067
          },
          {
            "id": "f3-021",
            "nearest_wrong_jaccard": 0.071
          },
          {
            "id": "f4-048",
            "nearest_wrong_jaccard": 0.05
          },
          {
            "id": "f4-067",
            "nearest_wrong_jaccard": 0.079
          },
          {
            "id": "f4-092",
            "nearest_wrong_jaccard": 0.077
          },
          {
            "id": "f4-046",
            "nearest_wrong_jaccard": 0.087
          },
          {
            "id": "f4-018",
            "nearest_wrong_jaccard": 0.05
          },
          {
            "id": "f5-009",
            "nearest_wrong_jaccard": 0.037
          }
        ],
        "low_surface_plausibility_items": [],
        "cartoonish_items": [
          "f1-088",
          "f1-028",
          "f1-035",
          "f2-073",
          "f2-036",
          "f2-056",
          "f2-025",
          "f3-075",
          "f3-052",
          "f3-061",
          "f3-031",
          "f3-018",
          "f4-067",
          "f4-092",
          "f5-092",
          "f5-038"
        ],
        "stem_overlap_cue_items": [
          "f1-060",
          "f1-098",
          "f1-036",
          "f1-035",
          "f2-061",
          "f2-073",
          "f2-036",
          "f2-025",
          "f2-010",
          "f3-075",
          "f3-055",
          "f3-037",
          "f3-018",
          "f4-048",
          "f4-053",
          "f4-092",
          "f4-021",
          "f4-017",
          "f4-091",
          "f4-018",
          "f5-095"
        ],
        "length_cue_items": [
          "f1-022",
          "f1-060",
          "f1-098",
          "f1-040",
          "f1-088",
          "f1-079",
          "f1-084",
          "f1-063",
          "f1-028",
          "f2-061",
          "f2-073",
          "f2-019",
          "f2-036",
          "f2-026",
          "f2-025",
          "f3-070",
          "f3-075",
          "f3-055",
          "f3-037",
          "f4-048",
          "f4-067",
          "f4-037",
          "f4-092",
          "f4-021",
          "f4-046",
          "f4-091",
          "f5-028",
          "f5-053"
        ]
      }
    },
    "heldout_quality_limits": {
      "length_cue_ceiling": 0.27,
      "stem_overlap_ceiling": 0.39,
      "categorical_gap_ceiling": 0.13,
      "cartoonish_wrong_ceiling": 0.12,
      "weak_final_pair_ceiling": 0.32,
      "surface_plausible_floor": 0.95
    },
    "heldout_multiple_response_position_metrics": {
      "items": 9,
      "correct_letter_counts": {
        "A": 4,
        "B": 4,
        "C": 3,
        "D": 4,
        "E": 3
      },
      "letter_opportunities": {
        "A": 9,
        "B": 9,
        "C": 9,
        "D": 9,
        "E": 9
      },
      "correct_letter_rates": {
        "A": 0.444,
        "B": 0.444,
        "C": 0.333,
        "D": 0.444,
        "E": 0.333
      },
      "letter_rate_spread": 0.111,
      "key_sets": {
        "AB": 1,
        "BC": 1,
        "BD": 1,
        "BE": 1,
        "AE": 1,
        "AD": 1,
        "AC": 1,
        "CD": 1,
        "DE": 1
      },
      "max_key_set_share": 0.111,
      "position_spread_ceiling": 0.35
    }
  },
  "professional": {
    "single_answer_positions": {
      "B": 57,
      "A": 55,
      "D": 61,
      "C": 55
    },
    "max_position_deviation": 0.07,
    "multiple_response_items": 71,
    "multiple_response_select_sizes": {
      "2": 11,
      "3": 58,
      "4": 2
    },
    "multiple_response_correct_letter_counts": {
      "A": 43,
      "C": 30,
      "E": 35,
      "D": 36,
      "B": 39,
      "F": 21
    },
    "multiple_response_letter_opportunities": {
      "A": 71,
      "B": 71,
      "C": 71,
      "D": 71,
      "E": 71,
      "F": 49
    },
    "multiple_response_correct_letter_rates": {
      "A": 0.606,
      "B": 0.549,
      "C": 0.423,
      "D": 0.507,
      "E": 0.493,
      "F": 0.429
    },
    "multiple_response_letter_rate_spread": 0.183,
    "multiple_response_max_key_set_share": 0.099,
    "multiple_response_key_sets": {
      "ACE": 5,
      "ACD": 3,
      "AE": 3,
      "BCF": 1,
      "BEF": 3,
      "ACDF": 1,
      "ABF": 4,
      "ABC": 3,
      "BC": 2,
      "BD": 1,
      "AD": 3,
      "ABDE": 1,
      "ACF": 1,
      "BDE": 3,
      "BCD": 4,
      "CDE": 1,
      "ABD": 7,
      "CEF": 2,
      "ABE": 3,
      "BCE": 5,
      "ADF": 3,
      "BE": 1,
      "ADE": 4,
      "AEF": 2,
      "DEF": 1,
      "CDF": 2,
      "DE": 1,
      "BDF": 1
    },
    "multiple_response_position_spread_ceiling": 0.3,
    "multiple_response_key_set_share_ceiling": 0.3,
    "median_correct_wrong_length_ratio": 0.989,
    "duplicate_options": 0,
    "correct_unique_longest_rate": 0.158,
    "correct_unique_shortest_rate": 0.215,
    "longest_cue_items": [
      "p1-065",
      "p1-069",
      "p2-025",
      "p2-028",
      "p2-046",
      "p3-001",
      "p3-004",
      "p3-017",
      "p3-019",
      "p3-026",
      "p3-032",
      "p3-037",
      "p3-040",
      "p3-058",
      "p3-068",
      "p3-074",
      "p4-009",
      "p4-020",
      "p4-026",
      "p4-030",
      "p4-053",
      "p4-063",
      "p5-014",
      "p5-019",
      "p5-029",
      "p5-044",
      "p5-054",
      "p6-026",
      "p6-029",
      "p6-031",
      "p6-044",
      "p7-005",
      "p7-006",
      "p7-031",
      "p2-055",
      "p5-057"
    ],
    "shortest_cue_items": [
      "p1-011",
      "p1-029",
      "p1-031",
      "p1-032",
      "p1-035",
      "p1-040",
      "p1-050",
      "p1-051",
      "p1-055",
      "p1-056",
      "p1-064",
      "p2-004",
      "p2-005",
      "p2-009",
      "p2-022",
      "p2-032",
      "p2-054",
      "p3-008",
      "p3-016",
      "p3-028",
      "p3-030",
      "p3-043",
      "p3-044",
      "p3-052",
      "p3-055",
      "p3-057",
      "p4-016",
      "p4-019",
      "p4-039",
      "p4-044",
      "p4-060",
      "p4-066",
      "p5-010",
      "p5-011",
      "p5-016",
      "p5-020",
      "p5-025",
      "p5-056",
      "p6-010",
      "p6-012",
      "p6-015",
      "p6-019",
      "p6-033",
      "p6-038",
      "p6-043",
      "p7-001",
      "p7-010",
      "p7-011",
      "p7-024"
    ],
    "answer_position_length_cue_ceiling": 0.24,
    "correct_highest_stem_overlap_rate": 0.329,
    "stem_overlap_cue_items": [
      "p1-003",
      "p1-005",
      "p1-016",
      "p1-023",
      "p1-027",
      "p1-029",
      "p1-032",
      "p1-034",
      "p1-037",
      "p1-038",
      "p1-040",
      "p1-043",
      "p1-048",
      "p1-050",
      "p1-053",
      "p1-054",
      "p1-056",
      "p1-059",
      "p1-060",
      "p1-067",
      "p1-070",
      "p2-006",
      "p2-007",
      "p2-009",
      "p2-014",
      "p2-016",
      "p2-017",
      "p2-019",
      "p2-035",
      "p2-041",
      "p2-043",
      "p2-045",
      "p2-049",
      "p2-051",
      "p2-053",
      "p3-007",
      "p3-015",
      "p3-016",
      "p3-017",
      "p3-028",
      "p3-047",
      "p3-050",
      "p3-052",
      "p3-055",
      "p3-056",
      "p3-071",
      "p3-077",
      "p3-082",
      "p4-017",
      "p4-021",
      "p4-032",
      "p4-033",
      "p4-035",
      "p4-036",
      "p4-040",
      "p4-053",
      "p4-055",
      "p4-060",
      "p4-067",
      "p5-010",
      "p5-037",
      "p5-038",
      "p5-053",
      "p6-005",
      "p6-016",
      "p6-023",
      "p6-041",
      "p6-048",
      "p6-052",
      "p7-001",
      "p7-002",
      "p7-013",
      "p7-014",
      "p7-020",
      "p7-024"
    ],
    "stem_overlap_cue_ceiling": 0.35,
    "categorical_correct_rate": 0.136,
    "categorical_wrong_rate": 0.17,
    "categorical_wrong_minus_correct": 0.034,
    "categorical_gap_ceiling": 0.12,
    "cartoonish_wrong_rate": 0.072,
    "cartoonish_items": [
      "p1-011",
      "p1-067",
      "p1-068",
      "p1-069",
      "p2-006",
      "p2-014",
      "p2-021",
      "p2-032",
      "p2-036",
      "p2-046",
      "p2-049",
      "p3-002",
      "p3-004",
      "p3-010",
      "p3-012",
      "p3-024",
      "p3-025",
      "p3-028",
      "p3-050",
      "p3-058",
      "p3-076",
      "p4-015",
      "p4-016",
      "p4-020",
      "p4-026",
      "p4-042",
      "p4-054",
      "p4-055",
      "p4-057",
      "p4-060",
      "p5-020",
      "p5-021",
      "p5-025",
      "p5-037",
      "p5-039",
      "p5-047",
      "p5-054",
      "p5-056",
      "p6-001",
      "p6-012",
      "p6-015",
      "p6-016",
      "p6-020",
      "p6-023",
      "p6-029",
      "p6-038",
      "p7-005",
      "p7-007",
      "p7-031"
    ],
    "cartoonish_wrong_rate_ceiling": 0.09,
    "nearest_wrong_jaccard_median": 0.136,
    "weak_final_pair_rate_lt_0_10": 0.259,
    "weak_final_pair_rate_ceiling": 0.28,
    "weak_final_pair_items": [
      {
        "id": "p1-051",
        "task_id": "1.4",
        "nearest_wrong_jaccard": 0.033
      },
      {
        "id": "p6-044",
        "task_id": "6.3",
        "nearest_wrong_jaccard": 0.044
      },
      {
        "id": "p6-055",
        "task_id": "6.4",
        "nearest_wrong_jaccard": 0.05
      },
      {
        "id": "p5-025",
        "task_id": "5.2",
        "nearest_wrong_jaccard": 0.053
      },
      {
        "id": "p5-038",
        "task_id": "5.1",
        "nearest_wrong_jaccard": 0.053
      },
      {
        "id": "p6-001",
        "task_id": "6.2",
        "nearest_wrong_jaccard": 0.053
      },
      {
        "id": "p6-030",
        "task_id": "6.5",
        "nearest_wrong_jaccard": 0.053
      },
      {
        "id": "p1-048",
        "task_id": "1.2",
        "nearest_wrong_jaccard": 0.059
      },
      {
        "id": "p4-065",
        "task_id": "4.1",
        "nearest_wrong_jaccard": 0.059
      },
      {
        "id": "p6-027",
        "task_id": "6.1",
        "nearest_wrong_jaccard": 0.059
      },
      {
        "id": "p3-022",
        "task_id": "3.6",
        "nearest_wrong_jaccard": 0.062
      },
      {
        "id": "p1-038",
        "task_id": "1.5",
        "nearest_wrong_jaccard": 0.065
      },
      {
        "id": "p1-031",
        "task_id": "1.6",
        "nearest_wrong_jaccard": 0.069
      },
      {
        "id": "p3-082",
        "task_id": "3.7",
        "nearest_wrong_jaccard": 0.069
      },
      {
        "id": "p1-040",
        "task_id": "1.1",
        "nearest_wrong_jaccard": 0.071
      },
      {
        "id": "p3-009",
        "task_id": "3.1",
        "nearest_wrong_jaccard": 0.071
      },
      {
        "id": "p3-073",
        "task_id": "3.7",
        "nearest_wrong_jaccard": 0.071
      },
      {
        "id": "p5-056",
        "task_id": "5.1",
        "nearest_wrong_jaccard": 0.071
      },
      {
        "id": "p1-016",
        "task_id": "1.4",
        "nearest_wrong_jaccard": 0.074
      },
      {
        "id": "p1-043",
        "task_id": "1.1",
        "nearest_wrong_jaccard": 0.074
      },
      {
        "id": "p3-010",
        "task_id": "3.4",
        "nearest_wrong_jaccard": 0.075
      },
      {
        "id": "p7-012",
        "task_id": "7.3",
        "nearest_wrong_jaccard": 0.075
      },
      {
        "id": "p2-022",
        "task_id": "2.2",
        "nearest_wrong_jaccard": 0.079
      },
      {
        "id": "p4-064",
        "task_id": "4.1",
        "nearest_wrong_jaccard": 0.079
      },
      {
        "id": "p3-033",
        "task_id": "3.8",
        "nearest_wrong_jaccard": 0.08
      },
      {
        "id": "p6-019",
        "task_id": "6.1",
        "nearest_wrong_jaccard": 0.08
      },
      {
        "id": "p3-024",
        "task_id": "3.1",
        "nearest_wrong_jaccard": 0.083
      },
      {
        "id": "p3-068",
        "task_id": "3.1",
        "nearest_wrong_jaccard": 0.083
      },
      {
        "id": "p4-054",
        "task_id": "4.5",
        "nearest_wrong_jaccard": 0.083
      },
      {
        "id": "p3-040",
        "task_id": "3.6",
        "nearest_wrong_jaccard": 0.086
      }
    ],
    "surface_plausible_distractor_distribution": {
      "2": 50,
      "3": 178
    },
    "surface_plausible_ge_2_rate": 1.0,
    "surface_plausibility_internal_floor": 0.995,
    "low_surface_plausibility_items": [],
    "option_length_cv_median": 0.104,
    "option_length_cv_p90": 0.197,
    "surface_risk_top": [
      {
        "id": "p5-054",
        "task_id": "5.3",
        "score": 3.87
      },
      {
        "id": "p4-053",
        "task_id": "4.3",
        "score": 3.818
      },
      {
        "id": "p2-049",
        "task_id": "2.1",
        "score": 3.791
      },
      {
        "id": "p5-037",
        "task_id": "5.4",
        "score": 3.77
      },
      {
        "id": "p6-044",
        "task_id": "6.3",
        "score": 3.767
      },
      {
        "id": "p3-017",
        "task_id": "3.4",
        "score": 3.692
      },
      {
        "id": "p6-016",
        "task_id": "6.1",
        "score": 3.692
      },
      {
        "id": "p4-055",
        "task_id": "4.1",
        "score": 3.66
      },
      {
        "id": "p7-014",
        "task_id": "7.1",
        "score": 3.638
      },
      {
        "id": "p3-071",
        "task_id": "3.2",
        "score": 3.6
      },
      {
        "id": "p4-026",
        "task_id": "4.5",
        "score": 3.55
      },
      {
        "id": "p6-023",
        "task_id": "6.4",
        "score": 3.545
      },
      {
        "id": "p3-050",
        "task_id": "3.8",
        "score": 3.534
      },
      {
        "id": "p1-067",
        "task_id": "1.4",
        "score": 3.5
      },
      {
        "id": "p2-006",
        "task_id": "2.4",
        "score": 3.5
      },
      {
        "id": "p3-028",
        "task_id": "3.3",
        "score": 3.5
      },
      {
        "id": "p4-060",
        "task_id": "4.6",
        "score": 3.5
      },
      {
        "id": "p4-020",
        "task_id": "4.6",
        "score": 3.488
      },
      {
        "id": "p1-069",
        "task_id": "1.5",
        "score": 3.429
      },
      {
        "id": "p6-029",
        "task_id": "6.5",
        "score": 3.426
      }
    ],
    "explicit_giveaway_items": [],
    "heldout_form_quality": {
      "a": {
        "single_answer_items": 49,
        "correct_unique_longest_rate": 0.204,
        "correct_unique_shortest_rate": 0.245,
        "correct_highest_stem_overlap_rate": 0.286,
        "categorical_wrong_minus_correct": 0.034,
        "cartoonish_wrong_rate": 0.082,
        "weak_final_pair_rate_lt_0_10": 0.143,
        "surface_plausible_ge_2_rate": 0.98,
        "weak_final_pair_items": [
          {
            "id": "p5-048",
            "nearest_wrong_jaccard": 0.074
          },
          {
            "id": "p5-024",
            "nearest_wrong_jaccard": 0.093
          },
          {
            "id": "p5-043",
            "nearest_wrong_jaccard": 0.068
          },
          {
            "id": "p6-021",
            "nearest_wrong_jaccard": 0.05
          },
          {
            "id": "p6-006",
            "nearest_wrong_jaccard": 0.077
          },
          {
            "id": "p6-040",
            "nearest_wrong_jaccard": 0.071
          },
          {
            "id": "p7-028",
            "nearest_wrong_jaccard": 0.077
          }
        ],
        "low_surface_plausibility_items": [
          {
            "id": "p7-028",
            "plausible_wrong_options": 1
          }
        ],
        "cartoonish_items": [
          "p1-006",
          "p1-030",
          "p2-037",
          "p2-040",
          "p2-024",
          "p3-029",
          "p3-045",
          "p5-023",
          "p5-031",
          "p5-048",
          "p6-045",
          "p7-030"
        ],
        "stem_overlap_cue_items": [
          "p1-020",
          "p3-045",
          "p3-083",
          "p3-085",
          "p3-067",
          "p3-075",
          "p3-051",
          "p4-061",
          "p4-011",
          "p5-022",
          "p5-030",
          "p6-021",
          "p6-013",
          "p6-006"
        ],
        "length_cue_items": [
          "p1-006",
          "p1-020",
          "p1-030",
          "p1-052",
          "p2-037",
          "p2-040",
          "p3-045",
          "p3-067",
          "p3-075",
          "p3-051",
          "p4-061",
          "p4-011",
          "p4-002",
          "p5-031",
          "p5-022",
          "p5-026",
          "p5-030",
          "p6-046",
          "p6-006",
          "p6-040",
          "p7-028",
          "p7-026"
        ]
      },
      "b": {
        "single_answer_items": 46,
        "correct_unique_longest_rate": 0.217,
        "correct_unique_shortest_rate": 0.174,
        "correct_highest_stem_overlap_rate": 0.391,
        "categorical_wrong_minus_correct": 0.043,
        "cartoonish_wrong_rate": 0.072,
        "weak_final_pair_rate_lt_0_10": 0.196,
        "surface_plausible_ge_2_rate": 1.0,
        "weak_final_pair_items": [
          {
            "id": "p1-071",
            "nearest_wrong_jaccard": 0.043
          },
          {
            "id": "p1-012",
            "nearest_wrong_jaccard": 0.0
          },
          {
            "id": "p3-005",
            "nearest_wrong_jaccard": 0.095
          },
          {
            "id": "p5-055",
            "nearest_wrong_jaccard": 0.04
          },
          {
            "id": "p5-034",
            "nearest_wrong_jaccard": 0.056
          },
          {
            "id": "p5-001",
            "nearest_wrong_jaccard": 0.053
          },
          {
            "id": "p5-013",
            "nearest_wrong_jaccard": 0.083
          },
          {
            "id": "p6-014",
            "nearest_wrong_jaccard": 0.04
          },
          {
            "id": "p7-018",
            "nearest_wrong_jaccard": 0.083
          }
        ],
        "low_surface_plausibility_items": [],
        "cartoonish_items": [
          "p1-049",
          "p1-036",
          "p2-018",
          "p2-050",
          "p3-062",
          "p3-035",
          "p4-069",
          "p5-032",
          "p6-034",
          "p7-023"
        ],
        "stem_overlap_cue_items": [
          "p1-049",
          "p1-028",
          "p1-036",
          "p1-062",
          "p1-012",
          "p2-052",
          "p2-029",
          "p3-034",
          "p3-059",
          "p4-068",
          "p4-018",
          "p5-008",
          "p5-042",
          "p5-001",
          "p5-013",
          "p6-014",
          "p6-002",
          "p6-047"
        ],
        "length_cue_items": [
          "p1-036",
          "p2-044",
          "p2-047",
          "p3-069",
          "p3-059",
          "p3-061",
          "p3-021",
          "p4-024",
          "p4-068",
          "p4-025",
          "p5-041",
          "p5-055",
          "p5-013",
          "p6-037",
          "p6-002",
          "p6-034",
          "p7-023",
          "p7-008"
        ]
      }
    },
    "heldout_quality_limits": {
      "length_cue_ceiling": 0.27,
      "stem_overlap_ceiling": 0.39,
      "categorical_gap_ceiling": 0.13,
      "cartoonish_wrong_ceiling": 0.12,
      "weak_final_pair_ceiling": 0.32,
      "surface_plausible_floor": 0.95
    },
    "heldout_multiple_response_position_metrics": {
      "items": 31,
      "correct_letter_counts": {
        "A": 17,
        "E": 18,
        "C": 14,
        "B": 18,
        "F": 8,
        "D": 13
      },
      "letter_opportunities": {
        "A": 31,
        "B": 31,
        "C": 31,
        "D": 31,
        "E": 31,
        "F": 21
      },
      "correct_letter_rates": {
        "A": 0.548,
        "B": 0.581,
        "C": 0.452,
        "D": 0.419,
        "E": 0.581,
        "F": 0.381
      },
      "letter_rate_spread": 0.2,
      "key_sets": {
        "AE": 1,
        "CE": 1,
        "BCF": 2,
        "ACD": 2,
        "ABE": 2,
        "ADE": 2,
        "BEF": 2,
        "BCE": 2,
        "ABF": 1,
        "ABC": 3,
        "ADF": 2,
        "BDE": 3,
        "ACE": 2,
        "DE": 2,
        "ACF": 1,
        "ABD": 1,
        "BE": 1,
        "BCD": 1
      },
      "max_key_set_share": 0.097,
      "position_spread_ceiling": 0.35
    }
  }
}
~~~
