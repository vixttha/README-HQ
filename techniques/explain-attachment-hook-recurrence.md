<!-- catalog
{
  "title": "Explain attachment hook recurrence",
  "summary": "Describe attachment hooks as recurring and make commands idempotent.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "devcontainer-lifecycle",
    "research-expansion",
    "expansion-v017"
  ],
  "aliases": [],
  "evidence": "observed",
  "status": "active",
  "use_when": "An editor reconnects repeatedly."
}
-->

# Explain attachment hook recurrence

**Use when.** An editor reconnects repeatedly.

**Problem.** Setup repeats expensive operations.

**Practice.** Describe attachment hooks as recurring and make commands idempotent.

**Example (illustrative).** A postAttachCommand prints workspace status.

**Limits.** Use the implementation and configuration of the supported development container host. Lifecycle hooks and rebuilds can have different ownership, recurrence and persistence; verify a fresh container without production credentials. The example is illustrative, not an executed result.

**Result to check.** Reconnect twice and inspect side effects.

**Evidence.** [Primary research lead](https://github.com/devcontainers/spec/blob/main/docs/specs/devcontainerjson-reference.md). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Source reconciliation (2026-12-08).** [postAttachCommand](https://github.com/devcontainers/spec/blob/c95ffeed1d059abfe9ffbe79762dc2fa4e7c2421/docs/specs/devcontainerjson-reference.md#L76). The specification documents the hook as recurring on attachment. Observed in pinned source documentation; reader outcome not executed.
