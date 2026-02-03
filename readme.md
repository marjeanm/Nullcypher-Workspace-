# NullCypher v2: Security-First Multi-Agent AI System

A governance-aware AI framework demonstrating security-first design patterns, agent-based architecture, and OWASP/NIST alignment principles.

Built to explore how AI systems can be architected with identity boundaries, access controls, and governance constraints baked into the core design—not bolted on afterward.

---

## 🎯 Purpose

NullCypher v2 demonstrates how to build AI systems that:
- Apply **security pre/post checks** to every request/response cycle
- Enforce **separation of concerns** through agent isolation
- Implement **least-privilege principles** at the agent level
- Maintain **human-in-the-loop governance** for critical decisions
- Align to **OWASP Top 10** and **NIST frameworks** from the ground up

This isn't just a chatbot—it's a reference architecture for building **governance-aware AI systems**.

---

## 🏗️ Architecture Overview

### Four-Agent Model

NullCypher operates through four specialized agents, each with explicit boundaries:

```
Request → Security Pre-Check → Route to Agent → Security Post-Check → Persona Format → Response
```

**1. Security Agent**
- **Role**: Validates inputs, sanitizes outputs, enforces invariants
- **Authority**: Can block requests/responses on security grounds
- **Boundaries**: Does not make UX or architecture decisions

**2. Persona Agent**  
- **Role**: Manages conversational tone, formatting, voice rules
- **Authority**: Proposes presentation style
- **Boundaries**: Cannot override security or introduce facts

**3. Memory Agent**
- **Role**: Defines persistence strategy, retrieval policy, data safety
- **Authority**: Proposes memory patterns
- **Boundaries**: Defers to Security Agent on safety constraints

**4. Architect Agent**
- **Role**: System design, module boundaries, component integration  
- **Authority**: Proposes structural changes
- **Boundaries**: Does not make security or UX decisions

### Security Pipeline

Every interaction flows through mandatory security gates:

1. **Pre-Check**: Validate input, classify intent, assess risk
2. **Agent Routing**: Direct to appropriate specialized agent(s)
3. **Post-Check**: Sanitize output, enforce security invariants
4. **Persona Formatting**: Apply voice rules (security-approved only)

**Key Principle**: Security checks are non-negotiable pipeline stages, not optional middleware.

---

## 🔐 Security Design Patterns

### Implemented Patterns

- **Defense in Depth**: Multiple security layers (pre-check, agent boundaries, post-check)
- **Fail Secure**: Default deny on security check failures
- **Separation of Duties**: Agents propose, humans authorize critical changes
- **Least Privilege**: Each agent has minimal necessary authority
- **Secrets Management**: No secrets in repository (externalized configuration)
- **Input Validation**: Security pre-checks validate all user input
- **Output Sanitization**: Security post-checks sanitize all responses

### Framework Alignment

**OWASP Top 10 Considerations**:
- Injection Prevention: Input validation in security pre-check
- Broken Access Control: Agent boundary enforcement
- Security Misconfiguration: Explicit security invariants
- Sensitive Data Exposure: Secrets externalization

**NIST Principles**:
- Documented security controls
- Clear responsibility boundaries  
- Human oversight for critical operations
- Audit trail through agent routing

---

## 🛠️ Technical Stack

- **Language**: Python 3.10+
- **Architecture**: Agent-based with router pattern
- **Design**: Modular, testable, documented
- **Deployment**: Local runtime (extensible to containerized deployment)

### Project Structure

```
nullcypher-workspace/
├── core/
│   ├── agents/          # Specialized agent implementations
│   │   ├── security.py  # Security validation & enforcement
│   │   ├── persona.py   # Voice & formatting rules
│   │   ├── memory.py    # Persistence & retrieval logic
│   │   └── architect.py # System design proposals
│   └── engine/
│       └── router.py    # Security-first request pipeline
├── docs/                # Architecture & design documentation
│   ├── 00_overview.md
│   ├── 10_architecture.md
│   ├── 20_persona_voice.md
│   ├── 30_security_governance.md
│   ├── 40_memory_spec.md
│   └── 50_build_plan.md
├── sandbox/             # Experimental development area
└── main.py              # Example usage & test cases
```

---

## 🚀 Quick Start

### Prerequisites

- Python 3.10 or higher
- Basic understanding of agent-based architectures

### Installation

```bash
# Clone the repository
git clone https://github.com/marjeanm/nullcypher-workspace.git
cd nullcypher-workspace

# Run example interactions
python main.py
```

### Example Usage

```python
from core.engine.router import Router, RequestContext
from core.agents import SecurityAgent, PersonaAgent, MemoryAgent, ArchitectAgent

# Initialize router with specialized agents
router = Router(
    security_agent=SecurityAgent(),
    persona_agent=PersonaAgent(),
    memory_agent=MemoryAgent(),
    architect_agent=ArchitectAgent()
)

# Process request through security pipeline
context = RequestContext(
    user_text="How do we implement MFA without locking out admins?",
    metadata={"domain": "security"}
)

response = router.handle(context)
print(response)
```

---

## 📚 Documentation

Comprehensive design documentation is available in the `/docs` directory:

- **[System Overview](docs/00_overview.md)**: Vision, principles, agent responsibilities
- **[Architecture](docs/10_architecture.md)**: Components, data flows, module boundaries  
- **[Persona & Voice](docs/20_persona_voice.md)**: Conversational design patterns
- **[Security & Governance](docs/30_security_governance.md)**: Security invariants, OWASP mapping, threat model
- **[Memory Specification](docs/40_memory_spec.md)**: Persistence tiers, retention policy
- **[Build Plan](docs/50_build_plan.md)**: Development roadmap from MVP to V2

---

## 🎓 What This Demonstrates

### For IAM/GRC Roles

- **Identity Boundaries**: Agent isolation mirrors identity segmentation
- **Access Control**: Least-privilege agent authority models
- **Governance**: Human-in-the-loop for critical decisions
- **Compliance Thinking**: NIST/OWASP framework alignment

### For Security Engineering Roles

- **Security-First Design**: Security as foundational architecture, not afterthought
- **Defense in Depth**: Multiple security layers working together
- **Threat Modeling**: Documented security invariants and attack surface
- **Secure Development**: No secrets in repo, explicit security controls

### For Software Engineering Roles

- **Clean Architecture**: Separation of concerns through agent model
- **Modular Design**: Testable, maintainable components
- **Documentation Discipline**: Architecture decisions documented
- **Professional Practices**: Structured project, clear boundaries

---

## 🚧 Current Status

**Phase**: MVP Development  
**Status**: Core pipeline functional, agents implemented, documentation complete

**Working**:
- Security pre/post check pipeline
- Agent routing and boundary enforcement
- Basic persona formatting
- Architecture documentation

**In Progress**:
- Memory persistence implementation
- Enhanced security rule engine
- Extended agent capabilities
- Production deployment patterns

---

## 🤝 Contributions

This is a research/portfolio project demonstrating security-aware AI architecture patterns. While not currently accepting contributions, the design patterns and architectural decisions are intended to be educational and adaptable.

Feel free to:
- Study the architecture for your own projects
- Adapt the security patterns to your use cases
- Reference the documentation structure
- Explore agent-based AI design

---

## 📫 Contact

**Marjean Mayo-Baker**  
Security Engineer | IAM & GRC Specialist  

- 🔗 [LinkedIn](https://www.linkedin.com/in/marjean-mayo-baker/)
- 🌐 [Portfolio](https://marjeanm.github.io/Portfolio-Marjean/)
- 🏗️ [Digital Ruins](https://thedigitalruins.com/)
- 📧 marjean_m@hotmail.com

---

## 📄 License

MIT License - See [LICENSE](LICENSE) file for details

---

## 🎯 Key Takeaway

> **NullCypher v2 demonstrates that AI systems can—and should—be architected with security, governance, and identity boundaries as foundational design principles, not retrofitted compliance theater.**

This project proves that concepts from IAM, GRC, and secure software development can be embedded into AI architecture from day one, creating systems that are governable, auditable, and aligned to security frameworks by design.

---

**Built with security awareness, documented with precision, architected for governance.**
