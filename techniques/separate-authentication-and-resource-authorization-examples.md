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

**Result to check.** Verify authorized and unauthorized fixture access separately.

**Evidence.** [Primary research lead](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html). Proposed documentation adaptation, not an independently executed target check.
