<!-- catalog
{
  "title": "Explain logging failure observability",
  "summary": "Describe actual detection or fallback behavior and avoid treating missing logs as proof of no events.",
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
  "use_when": "An application may fail to persist or deliver a log."
}
-->

# Explain logging failure observability

**Use when.** An application may fail to persist or deliver a log.

**Problem.** A failed log write can hide important evidence even while the application continues to process requests.

**Practice.** Describe actual detection or fallback behavior and avoid treating missing logs as proof of no events.

**Example (illustrative).** A disposable unavailable destination produces a documented logging diagnostic.

**Limits.** Use synthetic events and the documented access role. Never expose production secrets or personal data; preserve event identity and time basis when comparing records. The illustrative example is not an executed result.

**Result to check.** Simulate a benign destination failure and inspect the recorded outcome.

**Evidence.** [Primary research lead](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html). Proposed documentation adaptation, not an independently executed target check.
