# 48-reasoning-rule-form-parity

Status: **PASS**

Checks that held-out forms sample comparable reasoning-rule families rather than only comparable official objectives.

## Metrics

~~~json
{
  "foundation": {
    "rule_families": [
      "R01",
      "R02",
      "R03",
      "R04",
      "R05",
      "R06",
      "R07",
      "R08",
      "R09",
      "R10",
      "R11",
      "R12",
      "R13",
      "R14",
      "R16",
      "R17",
      "R18"
    ],
    "pairwise_js": [
      [
        "a",
        "b",
        0.0326
      ],
      [
        "a",
        "c",
        0.0489
      ],
      [
        "b",
        "c",
        0.0318
      ]
    ],
    "ceiling_js": 0.16,
    "missing_by_form": {
      "a": [],
      "b": [],
      "c": []
    }
  },
  "professional": {
    "rule_families": [
      "R01",
      "R02",
      "R03",
      "R04",
      "R05",
      "R06",
      "R07",
      "R08",
      "R09",
      "R10",
      "R11",
      "R12",
      "R13",
      "R14",
      "R15",
      "R16",
      "R17",
      "R18"
    ],
    "pairwise_js": [
      [
        "a",
        "b",
        0.0202
      ]
    ],
    "ceiling_js": 0.16,
    "missing_by_form": {
      "a": [],
      "b": []
    }
  }
}
~~~
