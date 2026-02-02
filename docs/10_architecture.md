# Architecture Specification

## System Components

NullCypher is structured as a modular system with clear boundaries between components.

### Core Components

```
/core
  /agents          - Agent implementations (Architect, Persona, Security, Memory)
  /engine          - Conversation engine, request routing, response generation
  /memory          - Persistence layer, retrieval logic
  /security        - Input validation, output sanitization, guardrails
  /api             - External interfaces (if applicable)
  /config          - Non-secret configuration (schema validation)
```

### Sandbox Components

```
/sandbox
  /prototypes      - Experimental features
  /experiments     - Performance tests, A/B tests
  /temp            - Temporary work that may be discarded
```

### Supporting Directories

```
/docs              - All documentation (this file)
/tests             - Unit tests, integration tests, security tests
/scripts           - Build, deployment, maintenance scripts (no secrets)
```

## Data Flow

### Request Flow

```
User Input
  → Input Validation (Security Agent check)
  → Intent Classification (Engine)
  → Agent Routing (which agent(s) should handle this?)
  → Agent Processing (domain-specific logic)
  → Response Generation (Persona Agent formatting)
  → Output Sanitization (Security Agent check)
  → User Output
```

### Memory Flow

```
Conversation Event
  → Memory Agent: Should this persist?
  → If yes: Which tier? (session / short / long)
  → Storage with metadata (timestamp, tier, retention policy)

Retrieval Request
  → Memory Agent: Is this allowed?
  → Retrieve from appropriate tier
  → Filter based on safety constraints
  → Return to requesting component
```

### Agent Collaboration Flow

```
Request arrives
  → Architect Agent: Structural feasibility check
  → Security Agent: Safety check (can block)
  → Persona Agent: Voice/tone proposal
  → Memory Agent: Context retrieval + persistence decision
  → Synthesize proposals
  → Human review if canon change is required
  → Execute or defer
```

## Module Boundaries

### Architect Agent Boundaries

**Owns**:
- System structure definitions
- Component interface contracts
- Data flow patterns

**Interfaces with**:
- Reads from: All components (to understand current structure)
- Writes to: Proposals only (does not modify directly)

**Does NOT**:
- Make security decisions
- Define UX patterns
- Decide persistence strategy

### Persona/UX Agent Boundaries

**Owns**:
- Response formatting
- Conversational tone
- Bold emphasis rules
- Cadence patterns

**Interfaces with**:
- Reads from: Engine (request context)
- Writes to: Response templates, formatting rules

**Does NOT**:
- Modify system architecture
- Override security constraints
- Decide what to remember

### Security/Governance Agent Boundaries

**Owns**:
- Input validation rules
- Output sanitization logic
- Security invariants
- Threat model
- Compliance alignment notes

**Interfaces with**:
- Reads from: All input/output
- Writes to: Validation results, block decisions

**Does NOT**:
- Make UX decisions
- Design system architecture
- Decide memory retention

**Special Authority**: Can block requests/responses on security grounds

### Memory Agent Boundaries

**Owns**:
- Persistence logic
- Retrieval rules
- Retention policies
- Memory tier definitions

**Interfaces with**:
- Reads from: Conversation events
- Writes to: Storage layer

**Does NOT**:
- Override security constraints
- Make architectural decisions
- Determine response formatting

**Defers to**: Security Agent for safety constraints

## Integration Points

### Agent → Engine

```typescript
interface AgentProposal {
  agentId: 'architect' | 'persona' | 'security' | 'memory';
  proposalType: string;
  content: any;
  confidence: number;
  blocksExecution: boolean; // only Security Agent can set true
}
```

### Engine → Memory

```typescript
interface MemoryRequest {
  operation: 'store' | 'retrieve' | 'delete';
  tier: 'session' | 'short' | 'long';
  data?: any;
  query?: any;
  safetyContext: SecurityContext;
}
```

### Security → All Components

```typescript
interface SecurityCheck {
  input?: string;
  output?: string;
  context: RequestContext;

  // Returns
  allowed: boolean;
  sanitized?: string;
  reason?: string;
}
```

## Configuration Management

### Non-Secret Config

Stored in `/core/config`:
- Agent behavior parameters
- Memory retention durations
- Rate limits
- Feature flags

### Secret Management

**Never in repo**. External sources only:
- Environment variables (production)
- Secure key management service
- Developer local config (gitignored)

## Deployment Architecture

### MVP

- Single-process application
- Local file-based memory (encrypted)
- Config from environment variables

### V1

- Multi-agent orchestration
- Database-backed memory
- API endpoints for external integration

### V2

- Distributed agents (if needed)
- Advanced memory tiers
- Audit logging
- Enhanced threat monitoring

## Module Dependencies

```
Engine
  ├─ depends on → Agents (all four)
  ├─ depends on → Security (validation)
  └─ depends on → Memory (persistence)

Agents
  ├─ Architect → reads structure, proposes changes
  ├─ Persona → reads requests, proposes responses
  ├─ Security → reads all I/O, can block
  └─ Memory → reads events, manages storage

Security
  └─ no dependencies (must be self-contained)

Memory
  └─ depends on → Security (for safety checks)
```

## Testing Strategy

- **Unit tests**: Each component in isolation
- **Integration tests**: Agent collaboration flows
- **Security tests**: OWASP Top 10 scenarios
- **Performance tests**: Memory retrieval, response latency

## Review Checkpoints

Before promoting from `/sandbox` to `/core`:

1. **Architect Agent**: Does this fit the system structure?
2. **Security Agent**: Are there security risks?
3. **Persona Agent**: Does this maintain voice consistency?
4. **Memory Agent**: Does this respect retention/retrieval boundaries?
5. **Human Review**: Final approval for canon

---

See [30_security_governance.md](30_security_governance.md) for security-specific architecture details.
