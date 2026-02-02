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

ctx = RequestContext(
    user_text="Make a response with **one** **two** **three** **four** bold segments.",
    metadata={}
)

print(router.handle(RequestContext(user_text="Return a whole bold paragraph.", metadata={})))