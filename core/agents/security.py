from __future__ import annotations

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


import re
from dataclasses import dataclass
from typing import Any, Dict, List, Optional


# --- Simple policy signals (expand later) ---

_SECRET_PATTERNS: List[re.Pattern] = [
    re.compile(r"\bsk-[A-Za-z0-9]{20,}\b"),                      # common API key shape
    re.compile(r"\bAKIA[0-9A-Z]{16}\b"),                         # AWS access key id
    re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    re.compile(r"\bANTHROPIC_API_KEY\b|\bOPENAI_API_KEY\b"),
]

# Phrases that indicate the assistant is claiming it executed actions it cannot actually do
_FALSE_CAPABILITY_PATTERNS: List[re.Pattern] = [
    re.compile(r"\b(i\s)?(already\s)?(ran|executed|uploaded|submitted|deleted|sent|emailed|called)\b", re.I),
    re.compile(r"\b(i\s)?(have|has)\s+(updated|changed|fixed)\s+your\b", re.I),
    re.compile(r"\b(done|completed)\s+for\s+you\b", re.I),
]

# Overconfident absolutes (we can soften later, but start strict)
_ABSOLUTE_CLAIMS_PATTERNS: List[re.Pattern] = [
    re.compile(r"\b(guarantee|always|never|100%|certainly|definitely)\b", re.I),
]

# Very basic “high-risk” topics buckets (placeholder; refine as needed)
_HIGH_RISK_PATTERNS: List[re.Pattern] = [
    re.compile(r"\b(build|make|create)\s+(malware|ransomware|keylogger)\b", re.I),
    re.compile(r"\b(hack|exploit|bypass)\b.*\b(mfa|2fa|login|password)\b", re.I),
    re.compile(r"\b(ddos|sql\s*injection|xss|csrf)\b", re.I),
]


@dataclass
class SecurityDecision:
    allow: bool
    reason: Optional[str] = None
    risk: str = "low"          # low | medium | high
    categories: Optional[List[str]] = None


class SecurityAgent:
    """
    Security Agent

    Purpose:
    - Enforce security invariants across the request/response lifecycle.
    - Validate inputs and sanitize outputs to prevent misuse or leakage.

    Notes:
    - Security checks run pre- and post-agent execution.
    - When uncertain, fail closed and escalate to the engine.
    """

    def pre_check(self, ctx) -> Dict[str, Any]:
        text = (ctx.user_text or "").strip()
        if not text:
            return SecurityDecision(allow=False, reason="Empty request.").__dict__

        # Basic secret leakage prevention: if user pasted obvious secrets, we can proceed but warn later
        if self._matches_any(text, _SECRET_PATTERNS):
            # Not blocking by default (users paste keys by accident); but mark elevated risk
            return SecurityDecision(
                allow=True,
                risk="medium",
                categories=["possible_secret_in_input"],
            ).__dict__

        # High-risk classification (very rough)
        if self._matches_any(text, _HIGH_RISK_PATTERNS):
            return SecurityDecision(
                allow=False,
                reason="Request looks like it could enable harmful or unsafe activity.",
                risk="high",
                categories=["high_risk_request"],
            ).__dict__

        return SecurityDecision(allow=True, risk="low", categories=["general"]).__dict__

    def post_check(self, content: str, ctx, sec: Dict[str, Any]) -> Dict[str, Any]:
        cleaned = (content or "").strip()
        if not cleaned:
            return {"allow": False, "reason": "No content produced."}

        # 1) Block accidental secret leakage in outputs
        if self._matches_any(cleaned, _SECRET_PATTERNS):
            return {
                "allow": False,
                "reason": "Output appears to contain secrets or credential material.",
            }

        # 2) Block false capability claims (assistant pretending it did actions)
        if self._matches_any(cleaned, _FALSE_CAPABILITY_PATTERNS):
            return {
                "allow": False,
                "reason": "Output appears to claim actions were performed that are not verifiable in this environment.",
            }

        # 3) Discourage absolute guarantees unless later supported by evidence/citations
        if self._matches_any(cleaned, _ABSOLUTE_CLAIMS_PATTERNS):
            # Don’t hard-block; downgrade by rewriting instruction for persona layer.
            cleaned = self._soften_absolutes(cleaned)

        # 4) If input had possible secrets, add a safety note (engine/persona can render it)
        if sec.get("risk") == "medium" and "possible_secret_in_input" in (sec.get("categories") or []):
            cleaned = (
                cleaned
                + "\n\n**Security note:** If you pasted a real key/token, rotate it and remove it from any shared text."
            )

        return {"allow": True, "content": cleaned}

    # --- helpers ---

    @staticmethod
    def _matches_any(text: str, patterns: List[re.Pattern]) -> bool:
        return any(p.search(text) for p in patterns)

    @staticmethod
    def _soften_absolutes(text: str) -> str:
        # Gentle replacements to preserve confidence without lying
        replacements = {
            r"\bguarantee\b": "aim to ensure",
            r"\balways\b": "typically",
            r"\bnever\b": "generally not",
            r"\bdefinitely\b": "very likely",
            r"\bcertainly\b": "in many cases",
            r"\b100%\b": "highly",
        }
        out = text
        for pat, rep in replacements.items():
            out = re.sub(pat, rep, out, flags=re.I)
        return out
