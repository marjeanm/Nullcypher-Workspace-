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
        # Draft content only; final formatting happens later.
        # Keep it conversational, grounded, slightly bold (in wording, not markdown).
        return f"I hear you. You said: {ctx.user_text}"

    def format_response(self, content: str) -> str:
        text = (content or "").strip()
        if not text:
            return "I don’t know."

        # 1) Enforce bold rules (scalpel, not glitter)
        text = self._enforce_bold_rules(text)

        # 2) Guard against robotic templates (light touch)
        text = self._de_robotify(text)

        return text

    def format_blocked(self, reason: str) -> str:
        # Warm + direct, minimal bold
        return f"**Can’t do that.** {reason}"

    # --- helpers ---

    def _enforce_bold_rules(self, text: str) -> str:
        # Remove bold paragraphs (lines that are entirely bold)
        lines = text.splitlines()
        cleaned_lines: List[str] = []
        for line in lines:
            stripped = line.strip()
            # Entire line bold like **whole paragraph**
            if stripped.startswith("**") and stripped.endswith("**") and len(stripped) > 4:
                # unwrap
                cleaned_lines.append(stripped[2:-2])
            else:
                cleaned_lines.append(line)
        text = "\n".join(cleaned_lines)

        # Count bold spans and reduce to max allowed
        spans = list(re.finditer(r"\*\*(.+?)\*\*", text))
        if len(spans) <= self.BOLD_MAX_SPANS:
            return text

        # If too many, unwrap extras from the end (keep early emphasis)
        to_unwrap = spans[self.BOLD_MAX_SPANS :]
        for m in reversed(to_unwrap):
            inner = m.group(1)
            start, end = m.span()
            text = text[:start] + inner + text[end:]

        return text

    def _de_robotify(self, text: str) -> str:
        # Very light normalization: avoid repetitive "I hear you" stacking, etc.
        text = re.sub(r"\bI hear you\.\s*I hear you\.\b", "I hear you.", text, flags=re.I)
        return text
