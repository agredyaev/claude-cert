# 49-trap-family-form-parity

Status: **PASS**

Checks parity of plausible failure/trap families across held-out forms.

## Metrics

~~~json
{
  "foundation": {
    "trap_families": [
      "T01",
      "T02",
      "T03",
      "T04",
      "T05",
      "T06",
      "T07",
      "T08",
      "T09",
      "T10",
      "T11",
      "T12",
      "T13",
      "T14",
      "T15"
    ],
    "pairwise_js": [
      [
        "a",
        "b",
        0.0167
      ],
      [
        "a",
        "c",
        0.0346
      ],
      [
        "b",
        "c",
        0.0272
      ]
    ],
    "ceiling_js": 0.18,
    "missing_by_form": {
      "a": [],
      "b": [],
      "c": []
    }
  },
  "professional": {
    "trap_families": [
      "T01",
      "T02",
      "T03",
      "T04",
      "T05",
      "T06",
      "T07",
      "T08",
      "T09",
      "T10",
      "T11",
      "T12",
      "T13",
      "T14",
      "T15"
    ],
    "pairwise_js": [
      [
        "a",
        "b",
        0.0172
      ]
    ],
    "ceiling_js": 0.18,
    "missing_by_form": {
      "a": [],
      "b": []
    }
  }
}
~~~
