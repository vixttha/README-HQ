<!-- catalog
{
  "title": "Describe workspace mount and working directory",
  "summary": "Publish mount destination and editor workspace directory separately.",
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
  "use_when": "A repository is mounted into a container."
}
-->

# Describe workspace mount and working directory

**Use when.** A repository is mounted into a container.

**Problem.** Commands assume the wrong path.

**Practice.** Publish mount destination and editor workspace directory separately.

**Example (illustrative).** The repository mounts under workspaces and opens a subdirectory.

**Limits.** Use the implementation and configuration of the supported development container host. Lifecycle hooks and rebuilds can have different ownership, recurrence and persistence; verify a fresh container without production credentials. The example is illustrative, not an executed result.

**Result to check.** Confirm pwd and repository root.

**Evidence.** [Primary research lead](https://github.com/devcontainers/spec/blob/main/docs/specs/devcontainerjson-reference.md). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Source reconciliation (2026-12-08).** [workspaceMount and workspaceFolder](https://github.com/devcontainers/spec/blob/c95ffeed1d059abfe9ffbe79762dc2fa4e7c2421/docs/specs/devcontainerjson-reference.md#L48-L49). The table separates workspace mounting from the folder opened by tooling. Observed in pinned source documentation; reader outcome not executed.
