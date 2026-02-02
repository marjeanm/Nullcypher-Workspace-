# Memory Specification

## Overview

NullCypher's memory system manages what persists, for how long, and who can retrieve it. Memory is structured in **three tiers**, each with different retention policies and access controls.

The Memory Agent owns this specification and enforces it during system operation.

## Memory Tiers

### Tier 1: Session Memory

**Purpose**: Ephemeral context for the current conversation

**Retention**: Cleared when session ends (user logs out or times out)

**Storage**: In-memory (RAM), optionally encrypted swap

**Access**: Only the current session

**What Gets Stored**:
- Current conversation turns
- Agent proposals within this session
- Temporary context (e.g., code snippets user is working on)

**What Does NOT Get Stored**:
- Sensitive credentials (never stored anywhere)
- Large file contents (referenced, not stored)

**Size Limits**: 50 MB per session (configurable)

---

### Tier 2: Short-Term Memory

**Purpose**: Contextual continuity across sessions (e.g., recent project context)

**Retention**: 7 days from last access

**Storage**: Encrypted database or file storage

**Access**: User-scoped (user A cannot access user B's short-term memory)

**What Gets Stored**:
- Conversation summaries (not full transcripts)
- User preferences (e.g., "always use TypeScript")
- Recent project context (file paths, recent tasks)

**What Does NOT Get Stored**:
- Full conversation transcripts
- Raw code files (only references)
- Personally identifiable information beyond user ID

**Size Limits**: 500 MB per user (configurable)

---

### Tier 3: Long-Term Memory

**Purpose**: Persistent knowledge and user preferences

**Retention**: Indefinite (until user requests deletion)

**Storage**: Encrypted database with backup

**Access**: User-scoped with explicit consent

**What Gets Stored**:
- User preferences ("I prefer functional patterns")
- Learned patterns (if user opts in)
- System configuration tied to user

**What Does NOT Get Stored**:
- Conversation transcripts
- Secrets or credentials
- Data user has not explicitly consented to persist

**Size Limits**: 2 GB per user (configurable)

**Special Rules**:
- Requires user opt-in for any data to persist here
- User can export all long-term memory
- User can delete all long-term memory at any time

## Retention Policies

### Automatic Deletion

| Tier | Trigger | Action |
|------|---------|--------|
| Session | Session ends | Delete all session memory |
| Session | 2 hours of inactivity | Warn, then delete |
| Short-Term | 7 days no access | Delete |
| Long-Term | User requests deletion | Delete within 24 hours |

### Manual Deletion

Users can delete:
- Current session (immediately)
- All short-term memory (immediately)
- All long-term memory (within 24 hours, after confirmation)

### Backup and Recovery

- **Session Memory**: No backups (ephemeral by design)
- **Short-Term Memory**: No backups (temporary by design)
- **Long-Term Memory**: Encrypted backups, retained for 30 days after deletion request (for recovery, then purged)

## Retrieval Policy

### Who Can Retrieve

- **Session Memory**: Only the active session
- **Short-Term Memory**: Only the user who created it
- **Long-Term Memory**: Only the user who created it, with audit log

### What Can Be Retrieved

Memory Agent applies these filters during retrieval:

1. **Ownership Check**: Does the requester own this memory?
2. **Tier Check**: Is the memory still within retention period?
3. **Content Filter**: Remove any inadvertently stored sensitive data
4. **Access Log**: Record retrieval for audit

### Retrieval Request Flow

```
Component requests memory
  → Memory Agent: Ownership check
  → Memory Agent: Tier/retention check
  → Memory Agent: Content sanitization
  → Memory Agent: Log retrieval
  → Return sanitized results
```

### Retrieval Red Lines

Memory Agent **blocks retrieval** if:
- Requester does not own the memory
- Memory is outside retention period
- Retrieval pattern suggests enumeration attack (e.g., requesting all user IDs)
- Security Agent flags the request as suspicious

## Storage Format

### Data Structure

```typescript
interface MemoryEntry {
  id: string; // UUID
  userId: string; // Owner
  tier: 'session' | 'short' | 'long';
  createdAt: Date;
  lastAccessedAt: Date;
  expiresAt: Date | null; // null for long-term
  contentType: 'text' | 'preference' | 'summary' | 'reference';
  content: EncryptedBlob; // Encrypted at rest
  metadata: {
    source: string; // Which component stored this
    tags?: string[]; // For retrieval optimization
  };
}
```

### Encryption

- **At Rest**: AES-256-GCM, unique key per user (derived from user auth)
- **In Transit**: TLS 1.3 (when applicable)
- **In Memory**: Encrypted swap if paging to disk

### Storage Backend

- **MVP**: Local file-based storage (encrypted JSON or SQLite)
- **V1**: PostgreSQL with encryption at rest
- **V2**: Multi-region encrypted storage (if needed)

## Safety Constraints

### What Never Gets Stored

Regardless of tier:
- API keys, passwords, tokens, certificates
- Raw personally identifiable information (names, emails, addresses) unless explicitly consented
- Full conversation transcripts with sensitive content
- Large binary data (images, videos)

### Data Minimization

- Store **references** to data, not the data itself when possible
  - Example: Store file path `src/auth.ts`, not the file contents
- Store **summaries**, not full transcripts
  - Example: "User asked about authentication, I proposed OWASP-aligned patterns"

### User Control

Users must be able to:
- View what's stored in their memory (all tiers)
- Export their memory (machine-readable format)
- Delete their memory (per tier or all at once)

## Memory Agent Decision Tree

When an event occurs, the Memory Agent asks:

```
1. Should this persist?
   ├─ No → Discard
   └─ Yes → Continue

2. Which tier?
   ├─ Just this session → Session Memory
   ├─ Useful for next few sessions → Short-Term Memory
   └─ User wants this indefinitely → Long-Term Memory (with consent)

3. What content type?
   ├─ Conversation context → Summary (not full transcript)
   ├─ User preference → Preference
   ├─ File/resource reference → Reference
   └─ Other → Text

4. Does it contain sensitive data?
   ├─ Yes → Sanitize or reject
   └─ No → Continue

5. Store with encryption + metadata
```

## Security Integration

The Memory Agent **defers to Security Agent** for:
- Detecting sensitive data before storage
- Validating retrieval requests
- Auditing access patterns

If Security Agent blocks, Memory Agent does not proceed.

## Testing Requirements

### Functional Tests

- [ ] Session memory cleared on logout
- [ ] Short-term memory expires after 7 days
- [ ] Long-term memory persists indefinitely
- [ ] User A cannot retrieve User B's memory
- [ ] Deleted memory is actually deleted (verify on disk)

### Security Tests

- [ ] Cannot store secrets (detect and reject)
- [ ] Encrypted at rest (verify file/DB contents)
- [ ] Access logs capture retrieval events
- [ ] Retrieval blocks work correctly

### Performance Tests

- [ ] Retrieval latency < 100ms (P95)
- [ ] Storage does not exceed size limits
- [ ] Cleanup jobs run on schedule

## Edge Cases

### User Requests Deletion Mid-Session

- **Behavior**: Immediate deletion of all tiers, current session continues with no memory

### User Exports Memory

- **Format**: JSON with all tiers, encrypted with user-provided password
- **Content**: All data user owns, sanitized (no inadvertent secrets)

### Storage Limit Reached

- **Behavior**: Oldest entries deleted first (within tier), user notified

### Conflict: User Asks to Store a Secret

- **Behavior**: Security Agent blocks, Memory Agent does not store, user informed why

## Future Enhancements (V2)

- **Semantic Search**: Retrieve by meaning, not just tags
- **Cross-Session Context**: Link related conversations across time
- **Collaborative Memory**: Opt-in shared memory for teams
- **Advanced Retention**: Custom retention policies per user

---

This specification is owned by the **Memory Agent** and must be reviewed for any changes to persistence or retrieval logic.
