# 57-feedback-parroting

Status: **PASS**

Rejects short distractor feedback that merely restates the wrong option.

## Metrics

~~~json
{
  "foundation": {
    "parroting": [],
    "definition": "wrong explanation <28 words and option/explanation cosine >=0.82"
  },
  "professional": {
    "parroting": [],
    "definition": "wrong explanation <28 words and option/explanation cosine >=0.82"
  }
}
~~~
