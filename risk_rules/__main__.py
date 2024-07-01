"""Command line entry point: python -m risk_rules ..."""
import argparse
import json
import sys

from . import score_applicant


def _text(value):
    """'-' reads stdin, '@path' reads a file, anything else is used as given."""
    if value is None:
        return None
    if value == "-":
        return sys.stdin.read()
    if value.startswith("@"):
        with open(value[1:], encoding="utf-8", newline="") as fh:
            return fh.read()
    return value


def _json(value):
    return json.loads(value)


def main(argv=None):
    parser = argparse.ArgumentParser(prog="risk-rules", description='KYC risk scoring with a rules file')
    parser.add_argument('applicant', type=_json, help='applicant as JSON')
    parser.add_argument('rules', type=_json, help='rules as JSON array')
    args = parser.parse_args(argv)

    result = score_applicant(args.applicant, args.rules)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
