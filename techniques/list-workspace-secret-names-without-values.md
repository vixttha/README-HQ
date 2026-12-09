<!-- catalog
{
  "title": "List workspace secret names without values",
  "summary": "Publish names, owners and intended access scopes only.",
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
  "use_when": "Remote environments consume account or repository secrets."
}
-->

# List workspace secret names without values

**Use when.** Remote environments consume account or repository secrets.

**Problem.** Readers do not know which credentials are required.

**Practice.** Publish names, owners and intended access scopes only.

**Example (illustrative).** TEST_API_TOKEN is supplied through workspace settings.

**Limits.** Use secret names and scope only, never values. Check availability in an authorized test codespace; secret changes and lifecycle timing vary, and Actions secrets are a separate store. The example is illustrative, not an executed result.

**Result to check.** Check presence without printing the value.

**Evidence.** [Primary research lead](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-your-account-specific-secrets-for-github-codespaces). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
