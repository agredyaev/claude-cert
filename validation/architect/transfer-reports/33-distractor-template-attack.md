# 33-distractor-template-attack

Status: **PASS**

Looks for repeated wrong-answer templates that reveal the unseen key without reading the scenario.

## Metrics

~~~json
{
  "foundation": {
    "items": 171,
    "shortcut_hits": 4,
    "shortcut_coverage": 0.0234,
    "ceiling": 0.08,
    "definition": "key wrong-neighbor <=0.20; >=2 distractors >=0.30; median wrong-key margin >=0.10",
    "examples": [
      [
        "f2-005",
        "2.5",
        "C",
        0.167,
        [
          0.35,
          0.322,
          0.226
        ],
        {
          "A": "f2-017",
          "B": "f2-068",
          "C": "f2-030",
          "D": "f2-017"
        }
      ],
      [
        "f4-043",
        "4.6",
        "B",
        0.184,
        [
          0.389,
          0.315,
          0.229
        ],
        {
          "A": "f4-074",
          "B": "f4-002",
          "C": "f4-002",
          "D": "f4-074"
        }
      ],
      [
        "f2-038",
        "2.5",
        "C",
        0.172,
        [
          0.354,
          0.354,
          0.189
        ],
        {
          "A": "f2-029",
          "B": "f2-029",
          "C": "f2-051",
          "D": "f2-017"
        }
      ],
      [
        "f4-049",
        "4.5",
        "D",
        0.065,
        [
          0.401,
          0.303,
          0.204
        ],
        {
          "A": "f4-014",
          "B": "f4-071",
          "C": "f4-016",
          "D": "f4-016"
        }
      ]
    ]
  },
  "professional": {
    "items": 95,
    "shortcut_hits": 3,
    "shortcut_coverage": 0.0316,
    "ceiling": 0.08,
    "definition": "key wrong-neighbor <=0.20; >=2 distractors >=0.30; median wrong-key margin >=0.10",
    "examples": [
      [
        "p3-075",
        "3.7",
        "C",
        0.192,
        [
          0.648,
          0.361,
          0.239
        ],
        {
          "A": "p3-052",
          "B": "p3-056",
          "C": "p3-082",
          "D": "p3-073"
        }
      ],
      [
        "p4-024",
        "4.1",
        "B",
        0.145,
        [
          0.363,
          0.331,
          0.255
        ],
        {
          "A": "p4-021",
          "B": "p4-021",
          "C": "p4-021",
          "D": "p4-021"
        }
      ],
      [
        "p7-008",
        "7.1",
        "A",
        0.14,
        [
          0.457,
          0.412,
          0.16
        ],
        {
          "A": "p7-015",
          "B": "p7-015",
          "C": "p7-015",
          "D": "p7-011"
        }
      ]
    ]
  }
}
~~~
