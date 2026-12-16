# 28-cross-form-objective-calibration

Status: **PASS**

Checks whole-form objective-mix parity so one held-out form cannot overemphasize a narrow subset of tasks.

## Metrics

~~~json
{
  "foundation": {
    "pairwise_form_mix": [
      [
        "a",
        "b",
        0.144,
        0.3833
      ],
      [
        "a",
        "c",
        0.1205,
        0.3167
      ],
      [
        "b",
        "c",
        0.127,
        0.35
      ]
    ],
    "ceilings": {
      "jensen_shannon": 0.15,
      "total_variation": 0.4
    },
    "missing_objectives": {
      "a": [],
      "b": [],
      "c": []
    }
  },
  "professional": {
    "pairwise_form_mix": [
      [
        "a",
        "b",
        0.0841,
        0.2698
      ]
    ],
    "ceilings": {
      "jensen_shannon": 0.15,
      "total_variation": 0.4
    },
    "missing_objectives": {
      "a": [],
      "b": []
    }
  }
}
~~~
