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

**Limits.** Use the actual session implementation and an isolated test account. Do not publish live tokens, cookies or credentials, and do not infer server invalidation from a client-side change alone. The illustrative example is not an executed result.

**Result to check.** Use two synthetic users with different authorized scopes and issue the same harmless protected request; assert the expected allow/deny result.

**Evidence.** [Primary research lead](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html). Proposed documentation adaptation, not an independently executed target check.

**Source reconciliation (2026-12-08).** [Permission validation on every request](https://github.com/OWASP/CheatSheetSeries/blob/560f4909c65fd272ee04b6c4e4b4c0c94e87f108/cheatsheets/Authorization_Cheat_Sheet.md#L39-L41). A successful sign-in is distinct from permission to perform the requested operation. This establishes source context only; the target check has not been executed.
