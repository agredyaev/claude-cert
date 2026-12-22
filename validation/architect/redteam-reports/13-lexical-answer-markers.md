# 13-lexical-answer-markers

Status: **PASS**

Finds training answer-marker vocabulary and requires the skew to reproduce on held-out items before failing.

## Metrics

{
  "foundation": {
    "training_candidates": 32,
    "heldout_validated_marker_count": 3,
    "validated_markers": [
      [
        "separately",
        12,
        2,
        11,
        12.06,
        6,
        5,
        0.833
      ],
      [
        "explicitly",
        13,
        2,
        10,
        12.99,
        5,
        3,
        0.6
      ],
      [
        "boundary",
        12,
        2,
        8,
        12.06,
        5,
        3,
        0.6
      ]
    ]
  },
  "professional": {
    "training_candidates": 23,
    "heldout_validated_marker_count": 2,
    "validated_markers": [
      [
        "does",
        8,
        5,
        10,
        3.06,
        7,
        5,
        0.714
      ],
      [
        "against",
        29,
        16,
        19,
        3.6,
        8,
        5,
        0.625
      ]
    ]
  }
}
