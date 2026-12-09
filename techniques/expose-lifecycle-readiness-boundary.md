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

**Limits.** Successful attachment does not prove a background service is accepting requests or that all optional setup completed. The example and proposed check are not target execution evidence.

**Result to check.** Compare hook completion and tool attachment with the documented waitFor value, then separately probe actual service readiness.

**Evidence.** [Primary research lead](https://github.com/devcontainers/spec/blob/main/docs/specs/devcontainerjson-reference.md). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Source reconciliation (2026-12-09).** [Inspected pinned source](https://github.com/devcontainers/spec/blob/c95ffeed1d059abfe9ffbe79762dc2fa4e7c2421/docs/specs/devcontainerjson-reference.md#L67-L77). waitFor controls which lifecycle hook tools await; the default is updateContentCommand, not necessarily postCreateCommand. This supports the documented mechanism, not a target execution or reader outcome.

**Related technique.** [Give a readiness check before the first request](give-a-readiness-check-before-the-first-request.md). This record addresses container tool attachment readiness; the linked practice checks actual application readiness.
