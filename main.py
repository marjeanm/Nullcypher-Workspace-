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

ctx = RequestContext(user_text="remember that I like bold but not too much", metadata={})
print(router.handle(ctx))
