<!-- catalog
{
  "title": "Explain audit action outcome semantics",
  "summary": "State how the event distinguishes attempted, denied and completed actions.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "security-logging",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "An audit event may record an attempt rather than a completed change."
}
-->

# Explain audit action outcome semantics

**Use when.** An audit event may record an attempt rather than a completed change.

**Problem.** A request recorded as attempted may be mistaken for a successful action when outcome semantics are unspecified.

**Practice.** State how the event distinguishes attempted, denied and completed actions.

**Example (illustrative).** A denied fixture write appears as a denied attempt, not a successful mutation.

**Limits.** Use synthetic events and the documented access role. Never expose production secrets or personal data; preserve event identity and time basis when comparing records. The illustrative example is not an executed result.

**Result to check.** Compare events for a permitted and a denied fixture action.

**Evidence.** [Primary research lead](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html). Proposed documentation adaptation, not an independently executed target check.
