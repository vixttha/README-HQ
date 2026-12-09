<!-- catalog
{
  "title": "Specify browser callback host for remote development",
  "summary": "Document the approved preview hostname and provider configuration.",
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
  "use_when": "Authentication uses redirect callbacks."
}
-->

# Specify browser callback host for remote development

**Use when.** Authentication uses redirect callbacks.

**Problem.** A localhost callback fails in a remote browser context.

**Practice.** Document the approved preview hostname and provider configuration.

**Example (illustrative).** Register the test workspace callback with the test identity provider.

**Limits.** Use private forwarded ports and authorized test callbacks. Container listening addresses differ from browser-facing URLs; do not make a service public merely to verify a preview. The example is illustrative, not an executed result.

**Result to check.** Run a test login without changing production settings.

**Evidence.** [Primary research lead](https://docs.github.com/en/codespaces/developing-in-a-codespace/forwarding-ports-in-your-codespace). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
