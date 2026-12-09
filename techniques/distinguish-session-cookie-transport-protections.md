<!-- catalog
{
  "title": "Distinguish session cookie transport protections",
  "summary": "Describe configured cookie attributes and their applicable deployment context without promising protections absent from the actual environment.",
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
  "use_when": "A service relies on cookie-based authentication."
}
-->

# Distinguish session cookie transport protections

**Use when.** A service relies on cookie-based authentication.

**Problem.** Cookie attributes can protect one transport or script-access boundary without providing every expected session protection.

**Practice.** Describe configured cookie attributes and their applicable deployment context without promising protections absent from the actual environment.

**Example (illustrative).** A production HTTPS deployment has separately documented cookie settings from local HTTP development.

**Limits.** Do not publish session identifiers or assume HttpOnly prevents every cross-site attack. Record actual browser, TLS and deployment conditions. The example is illustrative, not an executed result.

**Result to check.** In a disposable HTTPS fixture, inspect redacted Set-Cookie attribute names, applicable domain/path and secure origin. Compare the documented attributes with actual browser behavior without retaining cookie values.

**Evidence.** [OWASP pinned source](https://github.com/OWASP/CheatSheetSeries/blob/48077f69f5a2b5d623a8720aeb39a7ad95b03aa1/cheatsheets/Session_Management_Cheat_Sheet.md#cookies). Cookie attributes constrain different aspects of transmission and script access; their combination does not establish complete session security. Source mechanism inspected; target execution and README adoption remain unverified.

**Source reconciliation (2026-12-08).** [Cookie attributes](https://github.com/OWASP/CheatSheetSeries/blob/560f4909c65fd272ee04b6c4e4b4c0c94e87f108/cheatsheets/Session_Management_Cheat_Sheet.md#L131-L166). Secure, HttpOnly and SameSite serve different purposes; none proves complete session security. This establishes source context only; the target check has not been executed.
