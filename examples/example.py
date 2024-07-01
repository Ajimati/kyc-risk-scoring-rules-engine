import pathlib
import sys

# lets `python examples/example.py` run from a fresh clone, no install needed
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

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
