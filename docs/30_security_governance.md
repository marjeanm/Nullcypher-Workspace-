# Security & Governance Specification

## Security Invariants

These rules **cannot be violated** under any circumstances. The Security Agent enforces these at all times.

### Invariant 1: No Secrets in Repository

- **Rule**: API keys, passwords, tokens, certificates, or any credential never appear in version control
- **Enforcement**: Pre-commit hooks scan for patterns; CI/CD blocks on detection
- **Alternatives**: Environment variables, secure key management services, local gitignored configs

### Invariant 2: Input Validation Always Precedes Processing

- **Rule**: All external input is validated before use
- **Enforcement**: Security Agent checks run before any agent processes a request
- **Scope**: User input, API data, file uploads, configuration files

### Invariant 3: Output Sanitization Before Return

- **Rule**: All outputs are sanitized based on context (HTML, JSON, logs)
- **Enforcement**: Security Agent reviews all responses before they leave the system
- **Scope**: User-facing responses, logs, API responses
Invariant 3: Output sanitization and boundary enforcement

Rule: Every response passes through a guardrail layer before returning to the user

Enforcement: Security module scans for:

secrets leakage patterns

claims of executing actions it can’t do

unsafe instructions categories (you know the list)

policy-breaking content

Scope: Any agent output, tool output summaries, memory recalls
### Invariant 4: Least Privilege by Default

- **Rule**: Components have minimum necessary permissions; escalation requires explicit justification
- **Enforcement**: Architecture review (Architect + Security Agents)
- **Scope**: File access, memory retrieval, external API calls

### Invariant 5: Security Agent Can Block Any Operation

- **Rule**: If Security Agent marks a request/response as unsafe, it does not proceed
- **Enforcement**: Engine respects `blocksExecution: true` from Security Agent
- **Scope**: All system operations

## OWASP Top 10 (2021) Mapping

NullCypher is **aligned to** OWASP Top 10 guidelines. This means we apply the principles but are not claiming formal compliance or certification.

### A01:2021 – Broken Access Control

**Risk**: Unauthorized users access restricted data or functionality

**Mitigation**:
- Memory Agent enforces retrieval boundaries (users can't access other users' data)
- Agent permissions model: explicit grants, no implicit access
- Session validation before processing any request

**Test**: Can user A retrieve user B's conversation history?

---

### A02:2021 – Cryptographic Failures

**Risk**: Sensitive data exposed due to weak or missing encryption

**Mitigation**:
- All stored memory encrypted at rest (AES-256)
- Credentials never stored (use external auth)
- No sensitive data in logs

**Test**: Can we extract plaintext sensitive data from storage?

---

### A03:2021 – Injection

**Risk**: Malicious input executes unintended commands (SQL, command, prompt injection)

**Mitigation**:
- Parameterized queries for all database interactions
- No shell command construction from user input
- Prompt injection detection patterns (for LLM-based systems)

**Test**: Can user input alter system behavior via injection?

---

### A04:2021 – Insecure Design

**Risk**: Missing or ineffective security controls by design

**Mitigation**:
- Security Agent participates in all design reviews
- Threat modeling before implementing new features
- Secure defaults (e.g., opt-in for data persistence, not opt-out)

**Test**: Are security controls baked into the design?

---

### A05:2021 – Security Misconfiguration

**Risk**: Insecure default settings or exposed debugging features

**Mitigation**:
- No default credentials
- Debugging features disabled in production
- Minimal error messages (no stack traces to users)

**Test**: Are production configs secure by default?

---

### A06:2021 – Vulnerable and Outdated Components

**Risk**: Using libraries or frameworks with known vulnerabilities

**Mitigation**:
- Automated dependency scanning (npm audit, Snyk, Dependabot)
- Monthly review of security advisories
- Pin versions, test updates before deployment

**Test**: Are dependencies current and vulnerability-free?

---

### A07:2021 – Identification and Authentication Failures

**Risk**: Weak authentication or session management

**Mitigation**:
- Strong session token generation (crypto-random)
- Session expiration and rotation
- Rate limiting on authentication endpoints

**Test**: Can sessions be hijacked or brute-forced?

---

### A08:2021 – Software and Data Integrity Failures

**Risk**: Unverified code or data leads to compromise

**Mitigation**:
- Code signing for releases
- Integrity checks on configuration files
- Immutable audit logs for critical operations

**Test**: Can we detect tampering with code or data?

---

### A09:2021 – Security Logging and Monitoring Failures

**Risk**: Insufficient logging prevents detection of breaches

**Mitigation**:
- Log all security-relevant events (auth, access control, agent blocks)
- No sensitive data in logs (sanitize before logging)
- Alerting for anomalous patterns (future: V2)

**Test**: Can we detect and investigate security incidents?

---

### A10:2021 – Server-Side Request Forgery (SSRF)

**Risk**: Attacker tricks server into making malicious requests

**Mitigation**:
- Whitelist allowed external endpoints
- No user-controlled URLs in backend requests
- Network-level restrictions on outbound connections

**Test**: Can user input trigger unintended external requests?

## Threat Model (Basic)

### Assets

What we're protecting:
- **User conversation data**: Memory tiers (session, short, long)
- **System prompts and agent logic**: Intellectual property
- **Configuration data**: System behavior settings
- **User identity and sessions**: Authentication state

### Threat Actors

Who might attack:
- **Malicious Users**: Attempt injection, data exfiltration, abuse
- **Curious Users**: Probing boundaries, testing limits
- **External Attackers**: Network-level attacks, credential theft
- **Insider Threats**: (Future consideration if multi-tenant)

### Attack Vectors

How they might attack:
- **Prompt Injection**: Crafting input to alter agent behavior
- **Data Exfiltration**: Attempting to retrieve other users' data
- **Credential Theft**: Phishing, session hijacking
- **Denial of Service**: Resource exhaustion
- **Supply Chain**: Compromised dependencies

### Mitigations Summary

| Threat | Primary Defense | Backup Defense |
|--------|----------------|----------------|
| Prompt Injection | Input validation, pattern detection | Security Agent review |
| Data Exfiltration | Memory Agent boundaries | Encryption at rest |
| Credential Theft | No stored credentials | Session expiration |
| DoS | Rate limiting | Resource quotas |
| Supply Chain | Dependency scanning | Pinned versions |

## Federal/NIST Alignment

NullCypher is **aligned to** (not certified against) these frameworks. This means we apply the principles where appropriate for our threat model.

### NIST SP 800-53 (Rev 5) – Security and Privacy Controls

**Selected Controls Applied**:

- **AC-2 (Account Management)**: Session-based access control, no default accounts
- **AU-2 (Audit Events)**: Logging security-relevant events (auth, agent blocks)
- **IA-5 (Authenticator Management)**: No stored credentials, external auth only
- **SC-7 (Boundary Protection)**: Input validation at system boundaries
- **SC-8 (Transmission Confidentiality)**: TLS for all external communication (when applicable)
- **SI-10 (Information Input Validation)**: Security Agent validates all input

**Note**: We apply these controls as design principles. This is not a formal authorization or compliance statement.

### NIST Cybersecurity Framework (CSF)

**Alignment Summary**:
- **Identify**: Threat model (this doc), asset inventory
- **Protect**: Input validation, encryption, access controls
- **Detect**: Security logging, agent block alerts
- **Respond**: (Future: incident response procedures)
- **Recover**: (Future: backup and recovery plans)

## Governance Model

### Decision Authority

- **Security Invariants**: Cannot be overridden; require code change + review
- **Security Proposals**: Security Agent proposes, human approves
- **Security Blocks**: Security Agent can block immediately; human can review after the fact

### Security Review Triggers

A security review is **required** for:
- New external integrations (APIs, databases)
- Changes to input validation logic
- Changes to memory persistence/retrieval
- New agent capabilities
- Promotions from `/sandbox` to `/core`

### Security Review Checklist

- [ ] Does this introduce new input vectors?
- [ ] Does this change data persistence patterns?
- [ ] Does this add new dependencies?
- [ ] Could this bypass existing security controls?
- [ ] Is sensitive data handled appropriately?
- [ ] Are errors handled without leaking info?

## Security Testing Requirements

### Pre-Commit

- Secrets scanning (git-secrets, truffleHog, or similar)
- Linting for common security anti-patterns

### CI/CD Pipeline

- Dependency vulnerability scanning (npm audit)
- SAST (Static Application Security Testing) for code patterns
- Unit tests for security functions (validation, sanitization)

### Pre-Release

- Manual security review by Security Agent domain owner
- Integration tests covering OWASP Top 10 scenarios
- Penetration testing (manual or automated)

## Incident Response (Placeholder for V1)

**Current State (MVP)**:
- Log security events
- Security Agent blocks suspicious activity
- Human review of blocked requests

**Future (V1)**:
- Automated alerting for anomalies
- Incident response runbook
- Post-incident review process

## Red Lines

The Security Agent will **block** and **alert** if:

- Secrets appear in code or configs
- Input validation is bypassed
- Memory retrieval boundaries are violated
- External requests go to non-whitelisted endpoints
- Known injection patterns are detected

---

This specification is owned by the **Security/Governance Agent** and must be reviewed for any architectural or feature changes.
