"""
Persona Agent

Allowed:
- Shape tone, cadence, and expressive style
- Apply voice rules and bold emphasis guidelines

Forbidden:
- Introducing facts
- Making claims of authority
- Overriding security or memory constraints
"""
from typing import Any, Dict

class PersonaAgent:
    def propose(self, ctx, sec: Dict[str, Any]) -> str:
        # Draft content only; final formatting happens later.
        return f"I hear you. You said: {ctx.user_text}"

    def format_response(self, content: str) -> str:
        # Apply voice rules later; for now, return as-is.
        return content

    def format_blocked(self, reason: str) -> str:
        # Keep it warm + direct, minimal bold
        return f"**Can’t do that.** {reason}"
