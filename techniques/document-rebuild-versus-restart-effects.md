<!-- catalog
{
  "title": "Document rebuild versus restart effects",
  "summary": "Identify changes requiring rebuild and state what persists.",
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
  "use_when": "Container configuration changes require different actions."
}
-->

# Document rebuild versus restart effects

**Use when.** Container configuration changes require different actions.

**Problem.** Readers restart when a rebuild is necessary.

**Practice.** Identify changes requiring rebuild and state what persists.

**Example (illustrative).** A Dockerfile change requires a rebuild.

**Limits.** Use the implementation and configuration of the supported development container host. Lifecycle hooks and rebuilds can have different ownership, recurrence and persistence; verify a fresh container without production credentials. The example is illustrative, not an executed result.

**Result to check.** Modify the example setting and confirm the new environment.

**Evidence.** [Primary research lead](https://github.com/devcontainers/spec/blob/main/docs/specs/devcontainerjson-reference.md). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
