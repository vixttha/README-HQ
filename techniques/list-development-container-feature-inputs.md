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
  "evidence": "observed",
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

**Source reconciliation (2026-12-08).** [features and install order](https://github.com/devcontainers/spec/blob/c95ffeed1d059abfe9ffbe79762dc2fa4e7c2421/docs/specs/devcontainerjson-reference.md#L28-L29). The feature IDs, per-feature options and installation ordering are documented separately. Observed in pinned source documentation; reader outcome not executed.
