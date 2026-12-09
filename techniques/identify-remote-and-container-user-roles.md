<!-- catalog
{
  "title": "Identify remote and container user roles",
  "summary": "Describe each user setting and expected ownership.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "devcontainer-lifecycle",
    "research-expansion",
    "expansion-v017"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A container uses separate user settings."
}
-->

# Identify remote and container user roles

**Use when.** A container uses separate user settings.

**Problem.** File ownership and privileges surprise contributors.

**Practice.** Describe each user setting and expected ownership.

**Example (illustrative).** The editor connects as vscode while the image defines a default user.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Inspect effective user and workspace ownership.

**Evidence.** [Primary research lead](https://github.com/devcontainers/spec/blob/main/docs/specs/devcontainerjson-reference.md). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
