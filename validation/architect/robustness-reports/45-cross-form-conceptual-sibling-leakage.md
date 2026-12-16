# 45-cross-form-conceptual-sibling-leakage

Status: **PASS**

Prevents one held-out form from teaching a near-sibling question that appears on a later held-out form.

## Metrics

~~~json
{
  "foundation": {
    "high_confidence_pairs": 0,
    "ceiling": 6,
    "pair_counts": {},
    "pairs": [],
    "candidate_cross_form_pairs": 10800,
    "definition": "same objective; stem cosine >=0.52; keyed-answer cosine >=0.34"
  },
  "professional": {
    "high_confidence_pairs": 0,
    "ceiling": 4,
    "pair_counts": {},
    "pairs": [],
    "candidate_cross_form_pairs": 3969,
    "definition": "same objective; stem cosine >=0.52; keyed-answer cosine >=0.34"
  }
}
~~~
