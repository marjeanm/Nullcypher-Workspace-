# Build Plan: MVP → V1 → V2

## Overview

NullCypher will be built in three phases, each with clear milestones and acceptance criteria. All work starts in `/sandbox` and promotes to `/core` after review.

**Guiding Principles**:
- Security first: No milestone ships without security review
- Iterative: Each phase builds on the previous
- User-facing: Each phase delivers usable functionality

---

## Phase 0: Foundation (Pre-MVP)

**Goal**: Set up infrastructure and establish agent framework

### Milestones

#### M0.1: Repository Structure
- [ ] Create directory structure (`/core`, `/sandbox`, `/docs`, `/tests`, `/scripts`)
- [ ] Set up `.gitignore` (no secrets, no env files, no large binaries)
- [ ] Initialize git with pre-commit hooks (secrets scanning)
- [ ] Document contribution guidelines

**Acceptance Criteria**:
- All directories created
- Pre-commit hook blocks commits with secrets
- README explains project purpose

---

#### M0.2: Agent Framework (Minimal)
- [ ] Define agent interface (`AgentProposal` type)
- [ ] Implement basic agent routing (request → agent → proposal → response)
- [ ] Create stub agents (Architect, Persona, Security, Memory)
- [ ] Implement Security Agent's blocking capability

**Acceptance Criteria**:
- Request can be routed to any agent
- Security Agent can block a request
- All four agents have stub implementations

---

#### M0.3: Security Foundations
- [ ] Implement input validation framework
- [ ] Implement output sanitization framework
- [ ] Add secrets detection patterns
- [ ] Set up dependency scanning (npm audit)

**Acceptance Criteria**:
- Input validation catches basic injection patterns
- Output sanitization handles HTML/JSON contexts
- Pre-commit hook + CI/CD scan for secrets

---

## Phase 1: MVP (Minimum Viable Product)

**Goal**: Working conversational assistant with basic security and memory

**Target**: Single-user, local deployment, file-based storage

### Milestones

#### M1.1: Basic Conversation Engine
- [ ] Implement request parsing
- [ ] Implement response generation with Persona Agent formatting
- [ ] Add basic error handling
- [ ] Create simple CLI or web interface

**Acceptance Criteria**:
- User can send a text request
- System returns a formatted response
- Errors are handled gracefully (no crashes)

---

#### M1.2: Security Agent (Core)
- [ ] Implement OWASP A03 (Injection) mitigations
- [ ] Implement OWASP A07 (Authentication) basics (session tokens)
- [ ] Add input validation for common attack patterns
- [ ] Add output sanitization for HTML/JSON

**Acceptance Criteria**:
- SQL injection attempts are blocked
- XSS attempts are sanitized
- Session tokens are crypto-random and HTTPOnly

**Test**: Run OWASP ZAP or Burp Suite against the interface

---

#### M1.3: Memory Agent (Session Tier)
- [ ] Implement session memory (in-memory storage)
- [ ] Add session expiration (2 hours inactivity)
- [ ] Implement ownership checks (session-scoped)
- [ ] Add manual session clearing

**Acceptance Criteria**:
- Conversation context persists within a session
- Session clears after 2 hours inactivity
- User can manually clear session memory

**Test**: Verify memory is cleared after timeout

---

#### M1.4: Persona Agent (Voice)
- [ ] Implement bold emphasis rules
- [ ] Add response formatting (lists, code blocks)
- [ ] Create tone templates (warm, collaborative)
- [ ] Add cadence detection (explore vs execute mode)

**Acceptance Criteria**:
- Responses use bold appropriately (1-2 per paragraph)
- Code blocks are formatted with syntax highlighting
- Tone matches examples in `20_persona_voice.md`

**Test**: Human review of 20 sample responses

---

#### M1.5: Architect Agent (Basic)
- [ ] Document current system structure
- [ ] Implement proposal mechanism for structural changes
- [ ] Add integration with other agents (read-only)

**Acceptance Criteria**:
- Architect Agent can describe current system structure
- Architect Agent can propose changes (but not execute)

---

#### M1.6: MVP Integration & Testing
- [ ] Integrate all four agents into conversation flow
- [ ] Add end-to-end tests (user request → response)
- [ ] Security review by Security Agent owner
- [ ] Performance test (response latency)

**Acceptance Criteria**:
- All agents collaborate on a request
- Security Agent can block unsafe requests
- E2E tests pass with 100% success rate
- P95 response latency < 2 seconds

**Test**: Run through OWASP Top 10 test scenarios

---

### MVP Definition of Done

- [ ] User can have a conversation with NullCypher
- [ ] Session memory works (persists during session, clears after)
- [ ] Security Agent blocks injection attempts
- [ ] Responses follow voice guidelines
- [ ] No secrets in repository
- [ ] All tests pass
- [ ] Security review completed

---

## Phase 2: V1 (Version 1)

**Goal**: Multi-session memory, enhanced security, external storage

**Target**: Multi-user, database-backed, deployable

### Milestones

#### M2.1: Short-Term Memory
- [ ] Implement encrypted file or database storage
- [ ] Add 7-day retention policy with automated cleanup
- [ ] Implement user-scoped access controls
- [ ] Add conversation summarization (store summaries, not transcripts)

**Acceptance Criteria**:
- Memory persists across sessions (7 days)
- User A cannot access User B's memory
- Storage is encrypted at rest (verify on disk)
- Cleanup job runs daily

**Test**: Verify memory expires after 7 days

---

#### M2.2: Long-Term Memory (Opt-In)
- [ ] Implement user consent flow for long-term storage
- [ ] Add indefinite retention with user control
- [ ] Implement export functionality (JSON format)
- [ ] Implement deletion with 24-hour fulfillment

**Acceptance Criteria**:
- User must opt in before anything persists long-term
- User can export all their memory
- User can delete all their memory (verified on disk)

**Test**: Request deletion, verify data is gone after 24 hours

---

#### M2.3: Enhanced Security
- [ ] Implement rate limiting (aligned to OWASP A07)
- [ ] Add CAPTCHA for auth failures
- [ ] Implement session rotation
- [ ] Add security event logging

**Acceptance Criteria**:
- Login endpoint rate-limited (5 attempts/minute)
- CAPTCHA appears after 3 failed logins
- Session tokens rotate every 24 hours
- Security events logged (auth, blocks, access)

**Test**: Attempt brute force, verify rate limiting works

---

#### M2.4: Database Integration
- [ ] Set up PostgreSQL or similar
- [ ] Migrate from file-based to database storage
- [ ] Implement encryption at rest (database-level or application-level)
- [ ] Add database backup strategy

**Acceptance Criteria**:
- All memory tiers backed by database
- Encryption verified
- Automated backups run daily

---

#### M2.5: API Endpoints (Optional)
- [ ] Create REST or GraphQL API for external integration
- [ ] Add API authentication (token-based)
- [ ] Implement API rate limiting
- [ ] Document API with OpenAPI/Swagger

**Acceptance Criteria**:
- External clients can interact via API
- API requires authentication
- API rate limiting works

---

#### M2.6: Audit Logging
- [ ] Log all security events (auth, blocks, memory access)
- [ ] Implement log sanitization (no sensitive data)
- [ ] Add log retention policy (90 days)
- [ ] Create log analysis dashboard (simple)

**Acceptance Criteria**:
- All security events logged
- Logs contain no sensitive data
- Logs retained for 90 days, then purged

---

#### M2.7: V1 Integration & Testing
- [ ] Full security review (internal or external)
- [ ] Penetration testing (manual or automated)
- [ ] Performance testing (load test with 100 concurrent users)
- [ ] Documentation update (all specs reflect V1 features)

**Acceptance Criteria**:
- Security review passed with no critical findings
- Penetration test finds no exploitable vulnerabilities
- P95 latency < 2s under load
- Documentation is current

---

### V1 Definition of Done

- [ ] Multi-user support with user-scoped memory
- [ ] Short-term and long-term memory tiers work
- [ ] Enhanced security controls in place
- [ ] Database-backed storage with encryption
- [ ] Audit logging operational
- [ ] Security and performance testing passed
- [ ] API available (if applicable)

---

## Phase 3: V2 (Version 2)

**Goal**: Advanced features, scalability, governance

**Target**: Production-ready, multi-region (if needed), advanced monitoring

### Milestones

#### M3.1: Semantic Memory Search
- [ ] Implement vector embeddings for memory
- [ ] Add semantic search (retrieve by meaning, not keywords)
- [ ] Optimize retrieval performance

**Acceptance Criteria**:
- User can search memory semantically ("when did I ask about auth?")
- Retrieval latency < 500ms

---

#### M3.2: Advanced Threat Monitoring
- [ ] Add anomaly detection for access patterns
- [ ] Implement automated alerting for security events
- [ ] Create incident response runbook
- [ ] Add threat intelligence integration (optional)

**Acceptance Criteria**:
- Alerts trigger for suspicious patterns (e.g., rapid enumeration)
- Runbook exists and is tested
- Mean time to detect (MTTD) < 15 minutes

---

#### M3.3: Distributed Agents (If Needed)
- [ ] Separate agents into independent services
- [ ] Implement inter-agent communication (message queue or API)
- [ ] Add agent health monitoring

**Acceptance Criteria**:
- Agents run as separate processes
- System continues if one agent temporarily fails
- Health dashboard shows agent status

---

#### M3.4: Collaborative Memory (Opt-In)
- [ ] Allow users to opt into shared memory (teams)
- [ ] Implement team-scoped access controls
- [ ] Add admin controls for team memory

**Acceptance Criteria**:
- Users can opt into team memory
- Team A cannot access Team B's memory
- Team admins can manage team memory

---

#### M3.5: Compliance Reporting (If Needed)
- [ ] Generate compliance reports (aligned to NIST, OWASP)
- [ ] Add audit trail visualization
- [ ] Create compliance dashboard

**Acceptance Criteria**:
- Report generated on demand
- Audit trail is complete and immutable

---

#### M3.6: V2 Integration & Testing
- [ ] Full external security audit
- [ ] Load testing (1000+ concurrent users)
- [ ] Disaster recovery testing (simulate database failure)
- [ ] Final documentation review

**Acceptance Criteria**:
- External audit passed
- System handles 1000+ users
- Disaster recovery plan tested and works
- Documentation complete

---

### V2 Definition of Done

- [ ] Semantic memory search operational
- [ ] Advanced threat monitoring and alerting
- [ ] Distributed architecture (if needed)
- [ ] Collaborative memory (opt-in)
- [ ] Compliance reporting available
- [ ] External security audit passed
- [ ] Production-ready

---

## Development Workflow

### Per Milestone

1. **Prototype in `/sandbox`**
   - Implement feature
   - Write unit tests
   - Manual testing

2. **Agent Review**
   - Architect: Does it fit the system?
   - Security: Are there risks?
   - Persona: Does it maintain voice?
   - Memory: Does it respect retention boundaries?

3. **Human Review**
   - Code review
   - Approve or request changes

4. **Promote to `/core`**
   - Merge to main branch
   - Update documentation
   - Tag release (if applicable)

### Per Phase

1. **Complete all milestones**
2. **Integration testing**
3. **Security review**
4. **Performance testing**
5. **Documentation finalization**
6. **Phase retrospective** (what went well, what didn't)

---

## Success Metrics

### MVP
- 10 successful user conversations without errors
- Zero secrets in repository (verified by scan)
- Security Agent blocks 100% of test injection attempts

### V1
- 100 users onboarded
- 99.9% uptime over 30 days
- Zero data breaches
- User can export/delete their data

### V2
- 1000+ users
- P95 latency < 1s under load
- External audit passed with no critical findings
- Compliance reports generated on demand

---

## Risks & Mitigations

| Risk | Impact | Mitigation |
|------|--------|-----------|
| Security vulnerability discovered | High | Maintain updated dependencies, regular audits |
| Performance bottlenecks | Medium | Load testing early, optimize before scaling |
| Scope creep | Medium | Strict milestone definitions, defer non-critical features |
| Team capacity | Medium | Prioritize MVP, defer V2 features if needed |
| Compliance misinterpretation | High | Use "aligned to" language, consult experts if needed |

---

This build plan is **living documentation**. Update it as priorities shift or new requirements emerge.

**Next Steps**: Begin Phase 0 (Foundation) with M0.1 (Repository Structure).
