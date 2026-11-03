# 06-distractor-quality

**Status:** PASS

Anti-slop and answer-leak gate: position, length, lexical overlap, categorical wording, and explicit giveaway cues.

## Findings

- None.

## Metrics

~~~json
{
  "foundation": {
    "single_answer_positions": {
      "D": 74,
      "B": 74,
      "A": 87,
      "C": 59
    },
    "max_position_deviation": 0.197,
    "median_correct_wrong_length_ratio": 1.011,
    "duplicate_options": 0,
    "correct_unique_longest_rate": 0.173,
    "correct_unique_shortest_rate": 0.184,
    "correct_highest_stem_overlap_rate": 0.391,
    "categorical_correct_rate": 0.184,
    "categorical_wrong_rate": 0.312,
    "categorical_wrong_minus_correct": 0.128,
    "explicit_giveaway_items": []
  },
  "professional": {
    "single_answer_positions": {
      "B": 52,
      "A": 55,
      "D": 61,
      "C": 56
    },
    "max_position_deviation": 0.089,
    "median_correct_wrong_length_ratio": 1.0,
    "duplicate_options": 0,
    "correct_unique_longest_rate": 0.246,
    "correct_unique_shortest_rate": 0.25,
    "correct_highest_stem_overlap_rate": 0.339,
    "categorical_correct_rate": 0.174,
    "categorical_wrong_rate": 0.268,
    "categorical_wrong_minus_correct": 0.094,
    "explicit_giveaway_items": []
  }
}
~~~
