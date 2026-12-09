<!-- catalog
{
  "title": "List development container feature inputs",
  "summary": "Document enabled feature IDs, versions and options.",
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
  "use_when": "Reusable container features accept options."
}
-->

# List development container feature inputs

**Use when.** Reusable container features accept options.

**Problem.** Contributors cannot reproduce the configured toolchain.

**Practice.** Document enabled feature IDs, versions and options.

**Example (illustrative).** A Node feature selects a supported major release.

**Limits.** Use the implementation and configuration of the supported development container host. Lifecycle hooks and rebuilds can have different ownership, recurrence and persistence; verify a fresh container without production credentials. The example is illustrative, not an executed result.

**Result to check.** Inspect installed versions after rebuild.

**Evidence.** [Primary research lead](https://github.com/devcontainers/spec/blob/main/docs/specs/devcontainerjson-reference.md). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
