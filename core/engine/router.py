"""
NullCypher Router

Pipeline (non-negotiable):
1) Security pre-check (validate + classify)
2) Route to allowed agent(s)
3) Security post-check (sanitize + enforce invariants)
4) Persona formatting (voice rules applied last)
"""

from dataclasses import dataclass
from typing import Any, Dict, List, Optional


@dataclass
class RequestContext:
    user_text: str
    metadata: Dict[str, Any]


@dataclass
class AgentResult:
    agent: str
    content: str
    notes: Optional[Dict[str, Any]] = None


class Router:
    def __init__(self, security_agent, persona_agent, memory_agent, architect_agent):
        self.security = security_agent
        self.persona = persona_agent
        self.memory = memory_agent
        self.architect = architect_agent

    def handle(self, ctx: RequestContext) -> str:
        # 1) Security pre-check
        sec = self.security.pre_check(ctx)
        if not sec.get("allow", False):
            return self.persona.format_blocked(sec.get("reason", "Request blocked."))

        # 2) Route + execute
        results = self._route_and_execute(ctx, sec)

        # 3) Security post-check
        merged = self._merge_results(results)
        sanitized = self.security.post_check(merged, ctx, sec)
        if not sanitized.get("allow", False):
            return self.persona.format_blocked(sanitized.get("reason", "Response blocked."))

        # 4) Persona formatting (last)
        return self.persona.format_response(sanitized.get("content", ""))

    def _route_and_execute(self, ctx: RequestContext, sec: Dict[str, Any]) -> List[AgentResult]:
        intent = self._classify_intent(ctx.user_text)

        if intent == "memory":
            content = self.memory.propose(ctx, sec)
            return [AgentResult(agent="memory", content=content)]

        if intent == "architecture":
            content = self.architect.propose(ctx, sec)
            return [AgentResult(agent="architect", content=content)]

        if intent == "security":
            content = "Security guidance placeholder: ask a specific question about guardrails or risks."
            return [AgentResult(agent="security", content=content)]

        content = self.persona.propose(ctx, sec)
        return [AgentResult(agent="persona", content=content)]

    def _classify_intent(self, text: str) -> str:
        t = (text or "").lower()

        if any(k in t for k in ["remember", "forget", "memory", "store this"]):
            return "memory"

        if any(k in t for k in ["architecture", "design", "module", "router", "pipeline", "agents"]):
            return "architecture"

        if any(k in t for k in ["owasp", "nist", "compliance", "secure", "threat", "risk", "sanitize"]):
            return "security"

        return "general"

    def _merge_results(self, results: List[AgentResult]) -> str:
        return "\n\n".join(r.content for r in results if r.content).strip()
