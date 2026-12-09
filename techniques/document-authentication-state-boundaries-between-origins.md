<!-- catalog
{
  "title": "Document authentication state boundaries between origins",
  "summary": "Explain whether authentication is shared across those origins and which supported sign-in route applies.",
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
  "use_when": "A web product uses multiple origins or domains."
}
-->

# Document authentication state boundaries between origins

**Use when.** A web product uses multiple origins or domains.

**Problem.** A login on one origin may not authenticate a different origin even if both belong to the same product.

**Practice.** Explain whether authentication is shared across those origins and which supported sign-in route applies.

**Example (illustrative).** Two test origins have separate sessions unless an explicit integration supplies shared authentication.

**Limits.** Origins and cookie sites are different concepts. Do not widen credential scope for convenience or assume a shared parent domain grants resource access. The example is illustrative, not an executed result.

**Result to check.** Use two controlled fixture origins with synthetic test identities. Inspect cookie scope and storage isolation, verify the supported sign-in transition, and confirm that an unauthenticated origin is not incorrectly treated as authorized.

**Evidence.** [OWASP pinned source](https://github.com/OWASP/CheatSheetSeries/blob/48077f69f5a2b5d623a8720aeb39a7ad95b03aa1/cheatsheets/Session_Management_Cheat_Sheet.md#domain-and-path-attributes). Cookie scoping and browser storage scope determine where session state is available; authorization still needs separate validation. Source mechanism inspected; target execution and README adoption remain unverified.

**Source reconciliation (2026-12-08).** [Domain and path attributes](https://github.com/OWASP/CheatSheetSeries/blob/560f4909c65fd272ee04b6c4e4b4c0c94e87f108/cheatsheets/Session_Management_Cheat_Sheet.md#L166). Cookie scope is not identical to origin isolation, and a shared domain does not establish shared authorization. This establishes source context only; the target check has not been executed.
