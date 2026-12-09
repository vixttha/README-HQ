<!-- catalog
{
  "title": "Separate security event and application log purposes",
  "summary": "Identify which events belong to the security or audit stream and which are ordinary application diagnostics.",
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
  "use_when": "A system produces logs for several audiences."
}
-->

# Separate security event and application log purposes

**Use when.** A system produces logs for several audiences.

**Problem.** Ordinary application diagnostics may not contain the accountability and event detail required for security investigation.

**Practice.** Identify which events belong to the security or audit stream and which are ordinary application diagnostics.

**Example (illustrative).** A rejected sign-in event and a nonsecurity UI warning have different documented destinations.

**Limits.** Use synthetic events and the documented access role. Never expose production secrets or personal data; preserve event identity and time basis when comparing records. The illustrative example is not an executed result.

**Result to check.** Generate synthetic events and inspect their intended streams.

**Evidence.** [Primary research lead](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html). Proposed documentation adaptation, not an independently executed target check.
