# 43-negative-stem-integrity

Status: **PASS**

Rejects double-negation and excessive NOT/EXCEPT-style testing that rewards parsing traps over architecture judgment.

## Metrics

~~~json
{
  "foundation": {
    "items": 485,
    "negative_items": 3,
    "negative_share": 0.0062,
    "ceiling_share": 0.1,
    "double_negation": [],
    "malformed_negative_stems": [],
    "sample": [
      "f2-018",
      "f2-033",
      "f5-035"
    ]
  },
  "professional": {
    "items": 425,
    "negative_items": 0,
    "negative_share": 0.0,
    "ceiling_share": 0.1,
    "double_negation": [],
    "malformed_negative_stems": [],
    "sample": []
  }
}
~~~
