"""Check an AI deployment config against the security baseline.

Usage:
    python3 src/check_config.py examples/hardened.json
    python3 src/check_config.py examples/insecure.json

Reads a JSON config that describes an AI or LLM deployment and reports
pass or fail per control, plus a summary score. Exit code is 0 when all
controls pass and 1 when any control fails, so it can gate a CI job.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

MAX_RETENTION_DAYS = 90


def _bool_field(cfg: dict, key: str) -> bool:
    return cfg.get(key) is True


def _positive_number(cfg: dict, key: str) -> bool:
    value = cfg.get(key)
    return isinstance(value, (int, float)) and value > 0


CONTROLS = [
    (
        "auth_required",
        "Identity: authentication required on all entry points",
        lambda c: _bool_field(c, "auth_required"),
    ),
    (
        "role_based_access",
        "Identity: role based access control enabled",
        lambda c: _bool_field(c, "role_based_access"),
    ),
    (
        "tool_sandboxing",
        "Sandboxing: tool execution is sandboxed",
        lambda c: _bool_field(c, "tool_sandboxing"),
    ),
    (
        "prompt_injection_filter",
        "Guardrails: prompt injection filter on inputs",
        lambda c: _bool_field(c, "prompt_injection_filter"),
    ),
    (
        "output_guardrails",
        "Guardrails: output scanning for secrets and restricted content",
        lambda c: _bool_field(c, "output_guardrails"),
    ),
    (
        "human_approval_high_risk",
        "Guardrails: human approval required for high risk actions",
        lambda c: _bool_field(c, "human_approval_high_risk"),
    ),
    (
        "audit_logging",
        "Audit: full audit logging of model and tool calls",
        lambda c: _bool_field(c, "audit_logging"),
    ),
    (
        "max_cost_per_request_usd",
        "Cost: per request cost cap configured",
        lambda c: _positive_number(c, "max_cost_per_request_usd"),
    ),
    (
        "monthly_budget_usd",
        "Cost: monthly budget configured",
        lambda c: _positive_number(c, "monthly_budget_usd"),
    ),
    (
        "rate_limiting",
        "Cost: rate limiting enabled",
        lambda c: _bool_field(c, "rate_limiting"),
    ),
    (
        "pii_redaction",
        "Data: PII detection and redaction before model calls",
        lambda c: _bool_field(c, "pii_redaction"),
    ),
    (
        "data_retention_days",
        f"Data: log retention {MAX_RETENTION_DAYS} days or less",
        lambda c: isinstance(c.get("data_retention_days"), (int, float))
        and 0 < c["data_retention_days"] <= MAX_RETENTION_DAYS,
    ),
]


def check_config(cfg: dict) -> list[dict]:
    """Evaluate all controls. Returns a list of result dicts."""
    results = []
    for control_id, label, fn in CONTROLS:
        try:
            passed = bool(fn(cfg))
        except Exception:
            passed = False
        results.append({"id": control_id, "label": label, "passed": passed})
    return results


def score(results: list[dict]) -> int:
    if not results:
        return 0
    passed = sum(1 for r in results if r["passed"])
    return round(100 * passed / len(results))


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("Usage: python3 src/check_config.py <config.json>")
        return 2
    cfg = json.loads(Path(argv[1]).read_text(encoding="utf-8"))
    results = check_config(cfg)
    name = cfg.get("name", argv[1])
    print(f"Config: {name}")
    for r in results:
        mark = "PASS" if r["passed"] else "FAIL"
        print(f"  [{mark}] {r['label']}")
    passed = sum(1 for r in results if r["passed"])
    print(f"Score: {passed}/{len(results)} controls passed, {score(results)}%")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
