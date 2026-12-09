<!-- catalog
{
  "title": "Expose lifecycle readiness boundary",
  "summary": "State which lifecycle stage establishes readiness.",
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
  "use_when": "Setup tasks complete asynchronously."
}
-->

# Expose lifecycle readiness boundary

**Use when.** Setup tasks complete asynchronously.

**Problem.** Readers start work before dependencies are ready.

**Practice.** State which lifecycle stage establishes readiness.

**Example (illustrative).** Wait for dependency setup before running tests.

**Limits.** Use the implementation and configuration of the supported development container host. Lifecycle hooks and rebuilds can have different ownership, recurrence and persistence; verify a fresh container without production credentials. The example is illustrative, not an executed result.

**Result to check.** Open a fresh environment and run the documented check.

**Evidence.** [Primary research lead](https://github.com/devcontainers/spec/blob/main/docs/specs/devcontainerjson-reference.md). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
