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
        # 1) Security pre-check: validate + classify
        sec = self.security.pre_check(ctx)
        if not sec["allow"]:
            return self.persona.format_blocked(sec["reason"])

        # 2) Route to agent(s)
        results: List[AgentResult] = self._route_and_execute(ctx, sec)

        # 3) Security post-check: sanitize output + enforce invariants
        merged = self._merge_results(results)
        sanitized = self.security.post_check(merged, ctx, sec)

        if not sanitized["allow"]:
            return self.persona.format_blocked(sanitized["reason"])

        # 4) Persona formatting (voice rules applied last)
        return self.persona.format_response(sanitized["content"])

    def _route_and_execute(self, ctx: RequestContext, sec: Dict[str, Any]) -> List[AgentResult]:
        """
        Minimal routing rules for now.
        We’ll refine later, but we start simple and explicit.
        """
        text = ctx.user_text.lower()

        # Memory retrieval is engine-controlled; only call if allowed + useful.
        if "remember" in text or "memory" in text:
            content = self.memory.propose(ctx, sec)
            return [AgentResult(agent="memory", content=content)]

        # Architecture/system questions
        if any(k in text for k in ["architecture", "design", "module", "pipeline", "router"]):
            content = self.architect.propose(ctx, sec)
            return [AgentResult(agent="architect", content=content)]

        # Default: persona agent drafts a conversational response plan (not final formatting)
        content = self.persona.propose(ctx, sec)
        return [AgentResult(agent="persona", content=content)]

    def _merge_results(self, results: List[AgentResult]) -> str:
        # Simple merge for now; later we can add structured arbitration.
        return "\n\n".join([r.content for r in results]).strip()
