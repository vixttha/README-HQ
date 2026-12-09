<!-- catalog
{
  "title": "Differentiate workspace secrets from automation secrets",
  "summary": "Map each workflow to its credential source.",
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
  "use_when": "Development and CI use different secret stores."
}
-->

# Differentiate workspace secrets from automation secrets

**Use when.** Development and CI use different secret stores.

**Problem.** Contributors configure the wrong store.

**Practice.** Map each workflow to its credential source.

**Example (illustrative).** Codespace credentials are separate from Actions credentials.

**Limits.** Use secret names and scope only, never values. Check availability in an authorized test codespace; secret changes and lifecycle timing vary, and Actions secrets are a separate store. The example is illustrative, not an executed result.

**Result to check.** Check that each workflow references its documented store.

**Evidence.** [Primary research lead](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-your-account-specific-secrets-for-github-codespaces). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
