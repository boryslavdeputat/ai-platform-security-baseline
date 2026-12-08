# AI Platform Security Baseline

**Languages:** [English](README.md) · [Українська](README.uk.md)

Practical reference by Boryslav Deputat, Cloud / SRE / Platform / AI.

A security baseline for AI and LLM platforms: a concise threat model, a
controls checklist mapped to the threats, and a small checker script
that scores a deployment config against the baseline.

## What is inside

- `docs/threat-model.md` - five core threats for an LLM service: prompt
  injection, data exfiltration, excessive agency, model cost abuse and
  PII leakage, each with impact and mitigations.
- `docs/controls-checklist.md` - controls grouped by identity and
  access, sandboxing, guardrails, audit logging, cost limits and data
  handling, mapped back to the threats.
- `src/check_config.py` - reads a JSON config describing an AI
  deployment and reports pass or fail for 12 controls with a summary
  score. Exit code is 1 when any control fails, so it can gate CI.
- `examples/` - two example configs: `insecure.json` and
  `hardened.json`.
- `tests/` - pytest coverage for the checker.

## Run the checker

```bash
python3 src/check_config.py examples/hardened.json
python3 src/check_config.py examples/insecure.json
```

## Real example output

Hardened example config:

```text
Config: hardened-demo-service
  [PASS] Identity: authentication required on all entry points
  [PASS] Identity: role based access control enabled
  [PASS] Sandboxing: tool execution is sandboxed
  [PASS] Guardrails: prompt injection filter on inputs
  [PASS] Guardrails: output scanning for secrets and restricted content
  [PASS] Guardrails: human approval required for high risk actions
  [PASS] Audit: full audit logging of model and tool calls
  [PASS] Cost: per request cost cap configured
  [PASS] Cost: monthly budget configured
  [PASS] Cost: rate limiting enabled
  [PASS] Data: PII detection and redaction before model calls
  [PASS] Data: log retention 90 days or less
Score: 12/12 controls passed, 100%
```

Insecure example config:

```text
Config: insecure-demo-service
Score: 0/12 controls passed, 0%
```

(every control reports FAIL, and the exit code is 1)

## Run the tests

```bash
python3 -m pytest tests/
```

## Disclaimer

Educational and practical reference material. A passing score means the
config declares the baseline controls; it is not a penetration test and
does not prove the controls work as configured. Review it against your
own compliance requirements before production use.

## Contacts

- Portfolio: https://boryslavdeputat.com/
- ClawDBot: https://clawdbot.llc/
- Email: info@boryslavdeputat.com

## License

MIT. See [LICENSE](LICENSE).
