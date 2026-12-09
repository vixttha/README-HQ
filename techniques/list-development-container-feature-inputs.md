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

**Limits.** Feature options are feature-specific and mutable tags need not identify immutable artifacts. Record resolved versions when available. The example and proposed check are not target execution evidence.

**Result to check.** Read declared IDs, selected versions and options, then compare installed tool versions in a fresh container.

**Evidence.** [Primary research lead](https://github.com/devcontainers/spec/blob/main/docs/specs/devcontainerjson-reference.md). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Source reconciliation (2026-12-09).** [Inspected pinned source](https://github.com/devcontainers/spec/blob/c95ffeed1d059abfe9ffbe79762dc2fa4e7c2421/docs/specs/devcontainerjson-reference.md#L28-L29). Feature IDs and options are configured together; overrideFeatureInstallOrder can override dependency-derived installation order. This supports the documented mechanism, not a target execution or reader outcome.

**Related technique.** [document rebuild versus restart effects](document-rebuild-versus-restart-effects.md). Feature inputs and ordering, not which lifecycle operation applies a change.
