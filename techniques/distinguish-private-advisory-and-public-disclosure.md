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

**Problem.** A reader may submit sensitive vulnerability details publicly when a private reporting route is available, or mistake a private draft for a published advisory.

**Practice.** Explain the private advisory route and the separately published advisory destination without exposing vulnerability details prematurely.

**Example (illustrative).** A reporter uses the private route; a published advisory is linked after disclosure.

**Limits.** Use only read-only inspection or harmless synthetic fixtures. Do not publish, disclose or create real advisory reports during a documentation check. Distinguish configured private reporting from maintainer-only advisory operations and preserve embargoes.

**Result to check.** Read the repository's actual security policy, private-reporting availability and an already public advisory route if available. Verify the documentation labels each correctly without submitting reports or publishing any vulnerability information.

**Evidence.** [GitHub repository security advisories](https://docs.github.com/en/code-security/concepts/vulnerability-reporting-and-management/repository-security-advisories) and [private reporting guidance](https://docs.github.com/en/code-security/how-tos/report-and-fix-vulnerabilities/report-privately). Private reporting and public advisory publication are separate operations. Live sources inspected; target execution and README adoption remain unverified.

**Related technique.** [security reporting route](security-reporting-route.md). The general reporting technique directs readers to the authorized contact. This record distinguishes private handling from a separately published advisory.
