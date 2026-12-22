# 46-easy-tail-concentration

Status: **PASS**

Checks that no readiness form is padded with a disproportionate share of structurally easy training-level items.

## Metrics

~~~json
{
  "foundation": {
    "training_q20": 0.75,
    "forms": {
      "a": {
        "items": 60,
        "easy_items": 15,
        "easy_share": 0.25,
        "median": 1.071
      },
      "b": {
        "items": 60,
        "easy_items": 13,
        "easy_share": 0.2167,
        "median": 1.035
      },
      "c": {
        "items": 60,
        "easy_items": 11,
        "easy_share": 0.1833,
        "median": 1.026
      }
    },
    "ceiling_easy_share": 0.34
  },
  "professional": {
    "training_q20": 0.9972,
    "forms": {
      "a": {
        "items": 63,
        "easy_items": 21,
        "easy_share": 0.3333,
        "median": 1.284
      },
      "b": {
        "items": 63,
        "easy_items": 12,
        "easy_share": 0.1905,
        "median": 1.398
      }
    },
    "ceiling_easy_share": 0.34
  }
}
~~~
