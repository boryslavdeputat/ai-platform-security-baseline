# Threat Model for an LLM Service

A concise threat model for a production LLM or AI agent service. Each
threat lists the impact if it succeeds and the mitigations that belong
in the baseline. Control details live in
[controls-checklist.md](controls-checklist.md), and
`src/check_config.py` verifies the main ones automatically.

## 1. Prompt injection

Attacker input, direct or hidden inside retrieved documents and web
pages, overrides the system instructions and steers the model.

- Impact: policy bypass, leaked system prompts, unauthorized actions
  performed through connected tools.
- Mitigations: treat retrieved content as untrusted data, never as
  instructions; input filtering; least privilege tools; output checks
  before any action is executed; human approval for high risk actions.

## 2. Data exfiltration

The model is tricked into returning data it should not expose: other
users' records, internal documents, secrets from the environment.

- Impact: confidentiality breach, regulatory exposure, loss of trust.
- Mitigations: per user data scoping, no secrets in prompts or context,
  retrieval filters enforced outside the model, output guardrails that
  scan for secrets and restricted content.

## 3. Excessive agency

The agent has more tools, permissions or autonomy than the task needs,
so one bad output turns into real world damage.

- Impact: destructive changes, runaway workflows, financial loss.
- Mitigations: least privilege tool design, sandboxing, read only by
  default, approval gates for writes and external calls, kill switch.

## 4. Model cost abuse

Attackers or buggy loops generate unbounded model calls and token use.

- Impact: direct financial damage, quota exhaustion, denial of service
  for legitimate users.
- Mitigations: per user and per request cost limits, rate limiting,
  loop detection, budget alerts, model routing by task complexity.

## 5. PII leakage

Personal data flows into prompts, logs and third party model APIs
without control, or comes back out to the wrong user.

- Impact: privacy violations (GDPR, CCPA), breach notification duties.
- Mitigations: PII detection and redaction before model calls, log
  scrubbing, retention limits, data processing agreements with model
  providers, no training on customer data.

## Cross cutting note

None of these threats is solved by the model itself. They are platform
problems, and the fixes are platform controls: identity, sandboxing,
guardrails, audit logging, cost limits and data handling discipline.
