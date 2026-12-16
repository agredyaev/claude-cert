# 09-duplication-balance

**Status:** PASS

Checks repetition, objective balance, and semantic/ID leakage between training and held-out readiness.

## Findings

- None.

## Metrics

~~~json
{
  "foundation": {
    "exact_duplicate_stems": 0,
    "near_duplicate_pairs_sampled": 0,
    "near_duplicate_examples": [],
    "objective_count_min": 8,
    "objective_count_median": 10.0,
    "objective_count_max": 14,
    "objective_max_min_ratio": 1.75,
    "heldout_items": 180,
    "heldout_training_max_jaccard_same_task": 0.203,
    "heldout_training_max_pair": [
      "f4-048",
      "f4-050",
      0.203
    ],
    "heldout_training_jaccard_ceiling": 0.25,
    "heldout_pairs_at_or_above_0_25": 0,
    "heldout_leakage_examples": [],
    "readiness_form_id_overlap_pairs": 0
  },
  "professional": {
    "exact_duplicate_stems": 0,
    "near_duplicate_pairs_sampled": 0,
    "near_duplicate_examples": [],
    "objective_count_min": 6,
    "objective_count_median": 8.0,
    "objective_count_max": 10,
    "objective_max_min_ratio": 1.67,
    "heldout_items": 126,
    "heldout_training_max_jaccard_same_task": 0.209,
    "heldout_training_max_pair": [
      "p3-059",
      "p3-031",
      0.209
    ],
    "heldout_training_jaccard_ceiling": 0.25,
    "heldout_pairs_at_or_above_0_25": 0,
    "heldout_leakage_examples": [],
    "readiness_form_id_overlap_pairs": 0
  }
}
~~~
