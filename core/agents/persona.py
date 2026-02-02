import re
from typing import Any, Dict, List


class PersonaAgent:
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

    BOLD_MAX_SPANS = 3

    def propose(self, ctx, sec: Dict[str, Any]) -> str:
        user = (ctx.user_text or "").strip()

        # Avoid parroting the user's sentence back verbatim.
        # Offer a tight, collaborative next step.
        return (
            "Alright. I can do conversational + warm without getting mushy.\n\n"
            "Give me one of these so I match what you mean:\n"
            "- a sample message you want me to respond to\n"
            "- or 3 adjectives (e.g., calm, sharp, playful)\n"
            "- or the situation (work, school, parenting, build-mode)\n\n"
            "**Pick one**, and I’ll mirror it."
        )


    def format_response(self, content: str) -> str:
        text = (content or "").strip()
        if not text:
            return "I don’t know."

        text = self._enforce_bold_rules(text)
        text = self._de_robotify(text)
        return text

    def format_blocked(self, reason: str) -> str:
        return f"**Can’t do that.** {reason}"

    # --- helpers ---

    def _enforce_bold_rules(self, text: str) -> str:
        lines = text.splitlines()
        cleaned_lines: List[str] = []

        for line in lines:
            stripped = line.strip()
            if stripped.startswith("**") and stripped.endswith("**") and len(stripped) > 4:
                cleaned_lines.append(stripped[2:-2])
            else:
                cleaned_lines.append(line)

        text = "\n".join(cleaned_lines)

        spans = list(re.finditer(r"\*\*(.+?)\*\*", text))
        if len(spans) <= self.BOLD_MAX_SPANS:
            return text

        for m in reversed(spans[self.BOLD_MAX_SPANS :]):
            inner = m.group(1)
            start, end = m.span()
            text = text[:start] + inner + text[end:]

        return text

    def _de_robotify(self, text: str) -> str:
        return re.sub(
            r"\bI hear you\.\s*I hear you\.\b",
            "I hear you.",
            text,
            flags=re.I,
        )
