# Controls Checklist for AI and LLM Platforms

Each control maps to one or more threats from
[threat-model.md](threat-model.md). Controls marked "checker" are
verified automatically by `src/check_config.py`.

## Identity and access

- [ ] Authentication required for every API and UI entry point (checker)
- [ ] Role based access control, separate roles for users, operators and admins (checker)
- [ ] Per user and per tenant data scoping enforced outside the model
- [ ] Service accounts for tools with least privilege scopes
- Maps to: data exfiltration, excessive agency

## Sandboxing

- [ ] Tool execution runs in a sandbox with no ambient network or file access (checker)
- [ ] Agent writes limited to an explicit workspace or allowlist of paths
- [ ] Secrets are never present in the agent environment or prompts
- Maps to: prompt injection, excessive agency, data exfiltration

## Guardrails

- [ ] Input guardrails: prompt injection filtering on user and retrieved content (checker)
- [ ] Output guardrails: secret and restricted content scanning before release (checker)
- [ ] Human approval required for high risk or irreversible actions (checker)
- Maps to: prompt injection, data exfiltration, excessive agency

## Audit logging

- [ ] Every model call, tool call and approval logged with user, time and outcome (checker)
- [ ] Logs are append only and shipped to a system the agent cannot modify
- [ ] Alerting on blocked actions and policy violations
- Maps to: all threats (detection and forensics)

## Cost limits

- [ ] Per request token or cost cap configured (checker)
- [ ] Per user daily or monthly budget with alerts (checker)
- [ ] Rate limiting on all model facing endpoints (checker)
- [ ] Loop and retry limits for agent workflows
- Maps to: model cost abuse

## Data handling

- [ ] PII detection and redaction before model calls (checker)
- [ ] Log retention period defined and enforced, 90 days or less by default (checker)
- [ ] Customer data never used for model training without explicit consent
- [ ] Data processing agreements in place with model providers
- Maps to: PII leakage, data exfiltration
