"""A tiny, auditable rules engine for onboarding risk scores."""

__all__ = ["score_applicant"]

_MISSING = object()


def _get(obj, path):
    cur = obj
    for part in path.split("."):
        if isinstance(cur, dict) and part in cur:
            cur = cur[part]
        else:
            return _MISSING
    return cur


def _num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def _test(op, value, target):
    if op == "missing":
        return value is _MISSING
    if value is _MISSING:
        return False
    if op == "exists":
        return True
    if op == "eq":
        return value == target
    if op == "ne":
        return value != target
    if op in ("gt", "gte", "lt", "lte"):
        if not (_num(value) and _num(target)):
            return False
        return {"gt": value > target, "gte": value >= target, "lt": value < target, "lte": value <= target}[op]
    if op == "in":
        return value in target
    if op == "not_in":
        return value not in target
    if op == "contains":
        return (isinstance(value, str) and isinstance(target, str) and target in value) or (isinstance(value, list) and target in value)
    return False


_DEFAULT_BANDS = [{"max": 29, "level": "low"}, {"max": 59, "level": "medium"}, {"level": "high"}]


def score_applicant(applicant, rules, bands=None):
    triggered, total = [], 0
    for rule in rules:
        if _test(rule["op"], _get(applicant, rule["field"]), rule.get("value")):
            total += rule["points"]
            triggered.append({"id": rule["id"], "points": rule["points"], "reason": rule.get("reason", "")})
    level = "high"
    for band in bands or _DEFAULT_BANDS:
        if "max" not in band or total <= band["max"]:
            level = band["level"]
            break
    return {"score": total, "level": level, "triggered": triggered}
