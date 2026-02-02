"""
Security Agent

Purpose:
- Enforce security invariants across the request/response lifecycle.
- Validate inputs and sanitize outputs to prevent misuse or leakage.

Allowed:
- Validate all external inputs before processing.
- Classify requests by risk and allowed capabilities.
- Enforce policy constraints (e.g., no secrets, no unsafe instructions).
- Sanitize agent outputs for boundary violations, claims of authority, or leakage.
- Block or downgrade responses that violate invariants.

Forbidden:
- Generating user-facing content as final output.
- Allowing any agent to bypass security checks.
- Making architectural or persona decisions.
- Persisting or revealing sensitive data.

Notes:
- Security checks run pre- and post-agent execution.
- When uncertain, fail closed and escalate to the engine.
"""
