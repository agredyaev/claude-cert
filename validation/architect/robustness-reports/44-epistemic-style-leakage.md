# 44-epistemic-style-leakage

Status: **PASS**

Checks whether hedging, absolutes, or conditional phrasing become a content-free signal for the correct answer.

## Metrics

~~~json
{
  "foundation": {
    "correct_options": 326,
    "wrong_options": 911,
    "rates": {
      "hedge": {
        "correct": 0.0552,
        "wrong": 0.0856,
        "gap": -0.0304
      },
      "absolute": {
        "correct": 0.1503,
        "wrong": 0.1899,
        "gap": -0.0396
      },
      "conditional": {
        "correct": 0.1166,
        "wrong": 0.067,
        "gap": 0.0496
      }
    },
    "ceiling_abs_gap": 0.09
  },
  "professional": {
    "correct_options": 432,
    "wrong_options": 884,
    "rates": {
      "hedge": {
        "correct": 0.1181,
        "wrong": 0.0814,
        "gap": 0.0366
      },
      "absolute": {
        "correct": 0.1296,
        "wrong": 0.1776,
        "gap": -0.048
      },
      "conditional": {
        "correct": 0.0926,
        "wrong": 0.0475,
        "gap": 0.0451
      }
    },
    "ceiling_abs_gap": 0.09
  }
}
~~~
