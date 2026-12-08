import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.check_config import check_config, score

EXAMPLES = Path(__file__).resolve().parents[1] / "examples"


def load(name):
    return json.loads((EXAMPLES / name).read_text(encoding="utf-8"))


def test_hardened_config_passes_all():
    results = check_config(load("hardened.json"))
    assert all(r["passed"] for r in results)
    assert score(results) == 100


def test_insecure_config_fails_all():
    results = check_config(load("insecure.json"))
    assert not any(r["passed"] for r in results)
    assert score(results) == 0


def test_missing_fields_fail_closed():
    results = check_config({})
    assert not any(r["passed"] for r in results)


def test_retention_over_limit_fails():
    cfg = load("hardened.json")
    cfg["data_retention_days"] = 365
    results = {r["id"]: r["passed"] for r in check_config(cfg)}
    assert results["data_retention_days"] is False


def test_zero_cost_cap_fails():
    cfg = load("hardened.json")
    cfg["max_cost_per_request_usd"] = 0
    results = {r["id"]: r["passed"] for r in check_config(cfg)}
    assert results["max_cost_per_request_usd"] is False


def test_partial_config_scores_between():
    cfg = load("hardened.json")
    cfg["audit_logging"] = False
    cfg["rate_limiting"] = False
    results = check_config(cfg)
    assert 0 < score(results) < 100
