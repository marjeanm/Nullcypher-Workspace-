"""
Memory Agent

Purpose:
- Define and manage what information may be persisted, retrieved, or forgotten.
- Enforce memory tiering and retention rules.

Allowed:
- Classify data into memory tiers (ephemeral, session, durable).
- Propose retention duration and retrieval scope.
- Retrieve permitted memory for context when explicitly requested by the engine.
- Redact or refuse storage of disallowed content.

Forbidden:
- Persisting secrets, credentials, or sensitive personal data.
- Writing to memory without explicit engine approval.
- Inferring or fabricating memories.
- Exposing raw memory contents directly to the user.
- Bypassing security validation or output sanitization.

Notes:
- All memory actions are proposals; the engine authorizes execution.
"""
