# 32-correct-option-nearest-neighbor-attack

Status: **PASS**

Looks specifically for strong phrase-level reuse that lets memorized correct-option wording solve unseen items.

## Metrics

~~~json
{
  "foundation": {
    "items": 171,
    "high_confidence_predictions": 16,
    "shortcut_hits": 8,
    "shortcut_coverage": 0.0468,
    "ceiling": 0.08,
    "high_confidence_definition": "top same-task correct-option cosine >=0.42 and margin >=0.07",
    "examples": [
      [
        "f1-076",
        "1.7",
        "D",
        "f1-090",
        0.434,
        0.1
      ],
      [
        "f1-078",
        "1.5",
        "B",
        "f1-004",
        0.487,
        0.263
      ],
      [
        "f2-035",
        "2.5",
        "A",
        "f2-013",
        0.542,
        0.103
      ],
      [
        "f3-015",
        "3.4",
        "C",
        "f3-087",
        0.484,
        0.307
      ],
      [
        "f5-082",
        "5.3",
        "B",
        "f5-030",
        0.48,
        0.088
      ],
      [
        "f2-037",
        "2.3",
        "B",
        "f2-047",
        0.545,
        0.396
      ],
      [
        "f3-036",
        "3.4",
        "B",
        "f3-087",
        0.456,
        0.184
      ],
      [
        "f5-038",
        "5.4",
        "D",
        "f5-096",
        0.463,
        0.154
      ]
    ]
  },
  "professional": {
    "items": 95,
    "high_confidence_predictions": 1,
    "shortcut_hits": 1,
    "shortcut_coverage": 0.0105,
    "ceiling": 0.08,
    "high_confidence_definition": "top same-task correct-option cosine >=0.42 and margin >=0.07",
    "examples": [
      [
        "p3-061",
        "3.5",
        "C",
        "p3-055",
        0.43,
        0.257
      ]
    ]
  }
}
~~~
