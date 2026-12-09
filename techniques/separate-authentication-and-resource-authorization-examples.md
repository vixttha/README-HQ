<!-- catalog
{
  "title": "Separate authentication and resource authorization examples",
  "summary": "Show the distinction between valid authentication and permitted resource access using synthetic accounts.",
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
  "use_when": "A signed-in reader may lack permission for a resource."
}
-->

# Separate authentication and resource authorization examples

**Use when.** A signed-in reader may lack permission for a resource.

**Problem.** A successful login does not imply authorization to access every resource; conflating them hides permission failures.

**Practice.** Show the distinction between valid authentication and permitted resource access using synthetic accounts.

**Example (illustrative).** Two test users sign in successfully but can access only their own fixture objects.

**Limits.** Use only authorized test environments and synthetic objects. Do not expose real identifiers or infer access-control correctness from one successful login. The example is illustrative, not an executed result.

**Result to check.** Create two synthetic authenticated identities with distinct authorized fixture resources. Use the documented permitted request for each and a controlled cross-resource request expected to be denied. Record status and safe response shape.

**Evidence.** [OWASP pinned source](https://github.com/OWASP/CheatSheetSeries/blob/48077f69f5a2b5d623a8720aeb39a7ad95b03aa1/cheatsheets/Authorization_Cheat_Sheet.md#validate-the-permissions-on-every-request). Valid authentication is not itself permission to access a protected resource. Source mechanism inspected; target execution and README adoption remain unverified.

**Source reconciliation (2026-12-08).** [Permission validation on every request](https://github.com/OWASP/CheatSheetSeries/blob/560f4909c65fd272ee04b6c4e4b4c0c94e87f108/cheatsheets/Authorization_Cheat_Sheet.md#L39-L41). A successful sign-in is distinct from permission to perform the requested operation. This establishes source context only; the target check has not been executed.
