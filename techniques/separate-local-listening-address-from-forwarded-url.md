<!-- catalog
{
  "title": "Separate local listening address from forwarded URL",
  "summary": "Show the internal port and the platform-provided preview route.",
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
  "use_when": "A service runs inside a remote workspace."
}
-->

# Separate local listening address from forwarded URL

**Use when.** A service runs inside a remote workspace.

**Problem.** Readers try to open a container-local address externally.

**Practice.** Show the internal port and the platform-provided preview route.

**Example (illustrative).** Port 3000 maps to a generated browser URL.

**Limits.** Use private forwarded ports and authorized test callbacks. Container listening addresses differ from browser-facing URLs; do not make a service public merely to verify a preview. The example is illustrative, not an executed result.

**Result to check.** Open the private preview and verify the expected page.

**Evidence.** [Primary research lead](https://docs.github.com/en/codespaces/developing-in-a-codespace/forwarding-ports-in-your-codespace). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
