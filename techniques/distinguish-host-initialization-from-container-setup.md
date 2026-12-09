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
  "evidence": "observed",
  "status": "active",
  "use_when": "Development environments execute lifecycle hooks."
}
-->

# Distinguish host initialization from container setup

**Use when.** Development environments execute lifecycle hooks.

**Problem.** Readers cannot tell where commands run.

**Practice.** Label each hook with its execution host and prerequisites.

**Example (illustrative).** initializeCommand runs outside the container.

**Limits.** Host initialization may run more than once; do not run privileged or destructive setup merely to demonstrate execution context. The example and proposed check are not target execution evidence.

**Result to check.** In a disposable project write harmless host and container markers, then check their location after initialization and creation.

**Evidence.** [Primary research lead](https://github.com/devcontainers/spec/blob/main/docs/specs/devcontainerjson-reference.md). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Source reconciliation (2026-12-09).** [Inspected pinned source](https://github.com/devcontainers/spec/blob/c95ffeed1d059abfe9ffbe79762dc2fa4e7c2421/docs/specs/devcontainerjson-reference.md#L67-L74). initializeCommand runs on the source host, potentially a cloud host, whereas onCreateCommand and later setup run inside the container. This supports the documented mechanism, not a target execution or reader outcome.

**Related technique.** [explain attachment hook recurrence](explain-attachment-hook-recurrence.md). Host/container execution context, not attachment frequency.
