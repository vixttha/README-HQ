<!-- catalog
{
  "title": "Separate remote from container environment variables",
  "summary": "Document the scope of each variable injection mechanism.",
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
  "use_when": "Settings have distinct process scopes."
}
-->

# Separate remote from container environment variables

**Use when.** Settings have distinct process scopes.

**Problem.** A service cannot see editor-specific variables.

**Practice.** Document the scope of each variable injection mechanism.

**Example (illustrative).** remoteEnv configures editor subprocesses.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Inspect variables in the intended process only.

**Evidence.** [Primary research lead](https://github.com/devcontainers/spec/blob/main/docs/specs/devcontainerjson-reference.md). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
