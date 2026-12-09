<!-- catalog
{
  "title": "Explain role change and session refresh behavior",
  "summary": "Describe when updated permissions take effect and whether the current session needs renewal.",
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
  "use_when": "A user's privileges may change during an existing session."
}
-->

# Explain role change and session refresh behavior

**Use when.** A user's privileges may change during an existing session.

**Problem.** A user's privileges may change during an existing session. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Describe when updated permissions take effect and whether the current session needs renewal.

**Example (illustrative).** A test role change is recognized according to the documented refresh policy.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Change a disposable account role and inspect permitted actions before and after refresh.

**Evidence.** [Primary research lead](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html). Proposed documentation adaptation, not an independently executed target check.
