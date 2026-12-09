<!-- catalog
{
  "title": "Describe workspace secret availability timing",
  "summary": "Explain when secret changes become available and necessary restart actions.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "codespaces-secrets",
    "research-expansion",
    "expansion-v017"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "Credentials are added after environment creation."
}
-->

# Describe workspace secret availability timing

**Use when.** Credentials are added after environment creation.

**Problem.** Running processes may not receive new values.

**Practice.** Explain when secret changes become available and necessary restart actions.

**Example (illustrative).** Restart the workspace after adding a test secret.

**Limits.** Use secret names and scope only, never values. Check availability in an authorized test codespace; secret changes and lifecycle timing vary, and Actions secrets are a separate store. The example is illustrative, not an executed result.

**Result to check.** Verify presence in the intended new session.

**Evidence.** [Primary research lead](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-your-account-specific-secrets-for-github-codespaces). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
