# KYC risk scoring with a rules file

Keep your onboarding risk rules in data, get a score and the reasons behind it, and change the rules without touching code.

## Why

Risk scoring in onboarding usually starts as a pile of if statements, and the first question from compliance is why a particular applicant was flagged. Rules as data fix that: every rule has an id, a condition, points and a reason, and the result lists exactly which ones fired.

## Example

```python
from risk_rules import score_applicant

result = score_applicant(
    {'liveness_score': 0.42,
     'document': {'expired': False, 'suspect': True},
     'country': 'XX',
     'age': 19},
    [{'id': 'low_liveness',
      'field': 'liveness_score',
      'op': 'lt',
      'value': 0.5,
      'points': 40,
      'reason': 'liveness score below 0.5'},
     {'id': 'doc_suspect',
      'field': 'document.suspect',
      'op': 'eq',
      'value': True,
      'points': 30,
      'reason': 'document flagged by forensic check'},
     {'id': 'young',
      'field': 'age',
      'op': 'lt',
      'value': 18,
      'points': 15,
      'reason': 'under 18'}],
)
print(result)
```

Result:

```json
{
  "score": 70,
  "level": "high",
  "triggered": [
    {
      "id": "low_liveness",
      "points": 40,
      "reason": "liveness score below 0.5"
    },
    {
      "id": "doc_suspect",
      "points": 30,
      "reason": "document flagged by forensic check"
    }
  ]
}
```

Or from the command line:

```bash
python -m risk_rules '{"liveness_score":0.42,"document":{"expired":false,"suspect":true},"country":"XX","age":19}' '[{"id":"low_liveness","field":"liveness_score","op":"lt","value":0.5,"points":40,"reason":"liveness score below 0.5"},{"id":"doc_suspect","field":"document.suspect","op":"eq","value":true,"points":30,"reason":"document flagged by forensic check"},{"id":"young","field":"age","op":"lt","value":18,"points":15,"reason":"under 18"}]'
```

## Quick start

Needs Python 3.8 or newer and nothing else. From the repository folder:

```bash
cd kyc-risk-scoring-rules-engine
python -m unittest discover -s tests
```

## API

- `score_applicant(applicant, rules, bands=None)`

## How it works

- A rule names a field (dotted paths such as `document.expired` work), an operator, a value, the points to add and a human-readable reason.
- Operators: eq, ne, gt, gte, lt, lte, in, not_in, contains, exists, missing. A missing field only triggers `missing`, so incomplete data never fires a comparison by accident.
- Points can be negative, which makes it easy to lower the risk for a strong signal such as a passed liveness check.
- The total is mapped to a level through bands (low up to 29, medium up to 59 and high above, unless you pass your own).

## What it does not do

- The example rules and the numbers in them are illustrations. Calibrate them on your own data and with your compliance team.
- A score is a triage aid. Decisions about people need a process around them, and a human review path.

## Tests

Run `python -m unittest discover -s tests`. The cases in `tests/cases.json` come from published examples where those exist and from hand-checked values otherwise.

## When you outgrow this

The signals that feed rules like these (liveness score, face match score, document checks) come from SDKs: FaceOnLive provides liveness detection, face recognition and ID document recognition.

[FaceOnLive](https://faceonlive.com) · [GitHub](https://github.com/FaceOnLive)

## License

MIT, see [LICENSE](LICENSE).
