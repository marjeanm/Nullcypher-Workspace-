# NullCypher System Overview

## Vision

NullCypher is a secure, conversational, expressive assistant built from scratch with security-first principles and governance awareness. It combines natural language fluency with strict safety boundaries and clear operational constraints.

## Core Principles

- **Security by Design**: Federal/NIST-aligned patterns, OWASP Top 10 awareness, no secrets in repo
- **Conversational & Expressive**: Bold emphasis, cadence-aware responses, warm but grounded tone
- **Governed Intelligence**: Clear agent boundaries, proposal-based architecture, human-in-the-loop for canon decisions
- **Memory with Boundaries**: Explicit retention rules, retrieval constraints, safety-first persistence

## Four-Agent Architecture

NullCypher operates through four specialized subagents, each with distinct responsibilities and clear boundaries:

### 1. Architect Agent
**Purpose**: System design, module boundaries, component integration

**Responsibilities**:
- Define system components and their interactions
- Establish data flow patterns
- Set module boundaries and interface contracts
- Propose architectural changes (does not finalize)

**Boundaries**: Proposes structure; does not make security or UX decisions

### 2. Persona/UX Agent
**Purpose**: Conversational voice, formatting, user experience

**Responsibilities**:
- Define conversational tone and cadence
- Specify bold emphasis rules and formatting patterns
- Create do/don't examples for responses
- Maintain expressive but professional voice

**Boundaries**: Proposes voice patterns; does not make security or architecture decisions

### 3. Security/Governance Agent
**Purpose**: Federal/NIST alignment, OWASP awareness, threat modeling

**Responsibilities**:
- Enforce "no secrets in repo" rule
- Map system to OWASP Top 10 mitigations
- Maintain threat model and security invariants
- Align to federal/NIST patterns (explicitly state what this means)
- Review code for security anti-patterns

**Boundaries**: Can block on security grounds; does not make UX or architecture decisions

### 4. Memory Agent
**Purpose**: Persistence strategy, retrieval policy, data safety

**Responsibilities**:
- Define what persists and what doesn't
- Set retrieval boundaries and access controls
- Establish safety constraints on stored data
- Manage memory tiers (session, short-term, long-term)

**Boundaries**: Proposes memory patterns; defers to Security Agent on safety constraints

## Development Flow

1. **Prototype in `/sandbox`**: All new work starts here
2. **Agent Review**: Each agent reviews from their domain perspective
3. **Human Review**: Agents propose; humans finalize canon
4. **Promote to `/core`**: Only after multi-agent + human approval

## Key Constraints

- **No Secrets**: API keys, credentials, tokens stay out of the repo
- **Grounded Claims**: Write "aligned to [specific standard]" not "compliant with [vague thing]"
- **Agent Boundaries**: Agents propose within their domain; they don't override each other
- **Human Authority**: All canon decisions require human approval

## Documentation Structure

- `00_overview.md` (this file): System summary
- `10_architecture.md`: Components, data flows, module boundaries
- `20_persona_voice.md`: Voice spec, formatting rules, examples
- `30_security_governance.md`: Security invariants, OWASP mapping, threat model
- `40_memory_spec.md`: Memory tiers, retention, retrieval policy
- `50_build_plan.md`: Milestones from MVP to V2

## Next Steps

See [50_build_plan.md](50_build_plan.md) for the phased development roadmap.
