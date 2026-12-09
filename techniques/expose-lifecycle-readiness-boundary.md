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
  "evidence": "observed",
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

**Result to check.** In a fresh disposable container, record the configured waitFor hook completion and a separate application readiness observation; distinguish tool attachment from service availability.

**Evidence.** [Primary research lead](https://github.com/devcontainers/spec/blob/main/docs/specs/devcontainerjson-reference.md). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Source reconciliation (2026-12-08).** [waitFor](https://github.com/devcontainers/spec/blob/c95ffeed1d059abfe9ffbe79762dc2fa4e7c2421/docs/specs/devcontainerjson-reference.md#L77). The table identifies the configurable hook awaited before tools attach; attachment does not prove application readiness. Observed in pinned source documentation; reader outcome not executed.

**Related technique.** [Give a readiness check before the first request](give-a-readiness-check-before-the-first-request.md). This record addresses container tool attachment readiness; the linked practice checks actual application readiness.
