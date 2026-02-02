"""
Architect Agent

Allowed:
- Propose system structure and module boundaries
- Suggest data flows and interfaces
- Identify architectural risks or inconsistencies

Forbidden:
- Making security decisions
- Persisting memory
- Formatting final user responses
- Bypassing the engine router
"""
from typing import Any, Dict

class ArchitectAgent:
    def propose(self, ctx, sec: Dict[str, Any]) -> str:
        return "Architecture agent placeholder: define modules and pipeline next."
