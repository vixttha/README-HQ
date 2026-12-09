<!-- catalog
{
  "title": "Document session idle and absolute lifetime",
  "summary": "State actual idle and maximum lifetimes separately where supported and explain the reauthentication route.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "session-security",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A product uses time-limited authenticated sessions."
}
-->

# Document session idle and absolute lifetime

**Use when.** A product uses time-limited authenticated sessions.

**Problem.** An idle timeout and a maximum session age can expire sessions at different times during a long-running task.

**Practice.** State actual idle and maximum lifetimes separately where supported and explain the reauthentication route.

**Example (illustrative).** An idle test session expires sooner than its absolute maximum lifetime.

**Limits.** Use the actual session implementation and an isolated test account. Do not publish live tokens, cookies or credentials, and do not infer server invalidation from a client-side change alone. The illustrative example is not an executed result.

**Result to check.** Use a disposable account and inspect both configured expiration conditions.

**Evidence.** [Primary research lead](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html). Proposed documentation adaptation, not an independently executed target check.
