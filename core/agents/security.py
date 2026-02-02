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
from typing import Any, Dict

class SecurityAgent:
    def pre_check(self, ctx) -> Dict[str, Any]:
        # Fail closed on empty input
        text = (ctx.user_text or "").strip()
        if not text:
            return {"allow": False, "reason": "Empty request."}

        # Placeholder classification
        return {"allow": True, "risk": "low"}

    def post_check(self, content: str, ctx, sec: Dict[str, Any]) -> Dict[str, Any]:
        # Placeholder sanitizer: later we’ll add real checks
        cleaned = content.strip()
        if not cleaned:
            return {"allow": False, "reason": "No content produced."}
        return {"allow": True, "content": cleaned}
