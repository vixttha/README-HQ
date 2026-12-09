<!-- catalog
{
  "title": "Identify remote and container user roles",
  "summary": "Describe each user setting and expected ownership.",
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
  "use_when": "A container uses separate user settings."
}
-->

# Identify remote and container user roles

**Use when.** A container uses separate user settings.

**Problem.** File ownership and privileges surprise contributors.

**Practice.** Describe each user setting and expected ownership.

**Example (illustrative).** The editor connects as vscode while the image defines a default user.

**Limits.** Use the implementation and configuration of the supported development container host. Lifecycle hooks and rebuilds can have different ownership, recurrence and persistence; verify a fresh container without production credentials. The example is illustrative, not an executed result.

**Result to check.** Inspect effective user and workspace ownership.

**Evidence.** [Primary research lead](https://github.com/devcontainers/spec/blob/main/docs/specs/devcontainerjson-reference.md). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Source reconciliation (2026-12-08).** [remoteUser and containerUser](https://github.com/devcontainers/spec/blob/c95ffeed1d059abfe9ffbe79762dc2fa4e7c2421/docs/specs/devcontainerjson-reference.md#L17-L18). The table distinguishes the user of supporting tools from the user of the container. Observed in pinned source documentation; reader outcome not executed.
