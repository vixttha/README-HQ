<!-- catalog
{
  "title": "Explain forwarded port visibility",
  "summary": "State default visibility and authorized sharing conditions.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "codespaces-network",
    "research-expansion",
    "expansion-v017"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "Cloud workspaces expose local development services."
}
-->

# Explain forwarded port visibility

**Use when.** Cloud workspaces expose local development services.

**Problem.** Users confuse private access with public exposure.

**Practice.** State default visibility and authorized sharing conditions.

**Example (illustrative).** Keep a preview server private.

**Limits.** Use private forwarded ports and authorized test callbacks. Container listening addresses differ from browser-facing URLs; do not make a service public merely to verify a preview. The example is illustrative, not an executed result.

**Result to check.** Check port visibility in the workspace UI.

**Evidence.** [Primary research lead](https://docs.github.com/en/codespaces/developing-in-a-codespace/forwarding-ports-in-your-codespace). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
