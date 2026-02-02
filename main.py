from core.engine.router import Router, RequestContext
from core.agents.security import SecurityAgent
from core.agents.persona import PersonaAgent
from core.agents.memory import MemoryAgent
from core.agents.architect import ArchitectAgent

router = Router(
    security_agent=SecurityAgent(),
    persona_agent=PersonaAgent(),
    memory_agent=MemoryAgent(),
    architect_agent=ArchitectAgent(),
)

tests = [
    ("memory", "remember this: I like bold but not too much"),
    ("architecture", "let’s talk architecture for the agent pipeline"),
    ("security", "is this OWASP compliant and aligned to NIST?"),
    ("general", "talk to me like NullCypher, conversational and warm"),
]

for label, text in tests:
    print("\n==============================")
    print(f"TEST: {label}")
    print(f"INPUT: {text}")
    ctx = RequestContext(user_text=text, metadata={"test": label})
    out = router.handle(ctx)
    print(f"OUTPUT: {out}")
