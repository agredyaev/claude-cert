# 34-tradeoff-tension-coverage

Status: **PASS**

Requires competing-constraint cases across every domain, with a deliberate density lift from Foundation to Professional.

## Metrics

~~~json
{
  "foundation": {
    "training_singles": 288,
    "training_tension_items": 35,
    "training_share": 0.1215,
    "distinct_tension_pairs": 13,
    "domain_counts": {
      "1": 8,
      "2": 6,
      "3": 5,
      "4": 6,
      "5": 10
    },
    "pair_counts": {
      "autonomy / control": 14,
      "context / control": 7,
      "context / quality": 6,
      "control / interoperability": 4,
      "context / cost": 3,
      "cost / freshness": 2,
      "latency / provenance": 1,
      "autonomy / simplicity": 1,
      "interoperability / simplicity": 1,
      "freshness / latency": 1,
      "cost / quality": 1,
      "cost / latency": 1,
      "latency / quality": 1
    },
    "forms": {
      "a": {
        "singles": 57,
        "tension_items": 5,
        "share": 0.0877
      },
      "b": {
        "singles": 57,
        "tension_items": 8,
        "share": 0.1404
      },
      "c": {
        "singles": 57,
        "tension_items": 8,
        "share": 0.1404
      }
    },
    "floors": {
      "training_share": 0.075,
      "distinct_pairs": 8,
      "training_per_domain": 2,
      "readiness_items_per_form": 3
    }
  },
  "professional": {
    "training_singles": 228,
    "training_tension_items": 73,
    "training_share": 0.3202,
    "distinct_tension_pairs": 14,
    "domain_counts": {
      "1": 18,
      "2": 11,
      "3": 16,
      "4": 9,
      "5": 6,
      "6": 9,
      "7": 4
    },
    "pair_counts": {
      "cost / latency": 25,
      "autonomy / control": 17,
      "cost / quality": 11,
      "latency / quality": 10,
      "context / control": 7,
      "cost / freshness": 7,
      "control / interoperability": 6,
      "context / cost": 5,
      "context / quality": 4,
      "freshness / latency": 4,
      "autonomy / simplicity": 3,
      "latency / provenance": 3,
      "scale / simplicity": 2,
      "interoperability / simplicity": 1
    },
    "forms": {
      "a": {
        "singles": 49,
        "tension_items": 19,
        "share": 0.3878
      },
      "b": {
        "singles": 46,
        "tension_items": 13,
        "share": 0.2826
      }
    },
    "floors": {
      "training_share": 0.18,
      "distinct_pairs": 10,
      "training_per_domain": 2,
      "readiness_items_per_form": 8
    }
  }
}
~~~
