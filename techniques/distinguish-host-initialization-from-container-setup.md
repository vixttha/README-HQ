<!-- catalog
{
  "title": "Distinguish host initialization from container setup",
  "summary": "Label each hook with its execution host and prerequisites.",
  "tasks": [
    "handoff",
    "quickstart"
  ],
  "tags": [
    "devcontainer-lifecycle",
    "research-expansion",
    "expansion-v017"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "Development environments execute lifecycle hooks."
}
-->

# Distinguish host initialization from container setup

**Use when.** Development environments execute lifecycle hooks.

**Problem.** Readers cannot tell where commands run.

**Practice.** Label each hook with its execution host and prerequisites.

**Example (illustrative).** initializeCommand runs outside the container.

**Limits.** Use the implementation and configuration of the supported development container host. Lifecycle hooks and rebuilds can have different ownership, recurrence and persistence; verify a fresh container without production credentials. The example is illustrative, not an executed result.

**Result to check.** Check the hook runs on the intended filesystem.

**Evidence.** [Primary research lead](https://github.com/devcontainers/spec/blob/main/docs/specs/devcontainerjson-reference.md). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
