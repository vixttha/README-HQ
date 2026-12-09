<!-- catalog
{
  "title": "Distinguish private advisory and public disclosure",
  "summary": "Explain the private advisory route and the separately published advisory destination without exposing vulnerability details prematurely.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "governance"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A repository supports coordinated vulnerability handling."
}
-->

# Distinguish private advisory and public disclosure

**Use when.** A repository supports coordinated vulnerability handling.

**Problem.** A repository supports coordinated vulnerability handling. Without a clear explanation, readers can select an incorrect route or misinterpret the result.

**Practice.** Explain the private advisory route and the separately published advisory destination without exposing vulnerability details prematurely.

**Example (illustrative).** A reporter uses the private route; a published advisory is linked after disclosure.

**Limits.** Adapt this to the actual target capability and platform; do not assert compatibility, rights or execution that have not been established.

**Result to check.** Inspect that the stated reporting route and public advisory destination exist.

**Evidence.** Primary guidance: [advisory documentation](https://docs.github.com/en/code-security/reference/permissions/repository-security-advisory). This is a proposed README adaptation, not an independently observed reader outcome.
