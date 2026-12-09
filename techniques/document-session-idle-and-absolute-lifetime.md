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

**Problem.** A product uses time-limited authenticated sessions. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** State actual idle and maximum lifetimes separately where supported and explain the reauthentication route.

**Example (illustrative).** An idle test session expires sooner than its absolute maximum lifetime.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Use a disposable account and inspect both configured expiration conditions.

**Evidence.** [Primary research lead](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html). Proposed documentation adaptation, not an independently executed target check.
