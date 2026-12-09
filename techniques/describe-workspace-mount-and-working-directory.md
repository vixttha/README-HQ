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

**Limits.** Do not apply image-specific workspaceMount options blindly to Compose or assume that an opened directory is the repository root. The example and proposed check are not target execution evidence.

**Result to check.** In a disposable configured workspace compare pwd, git rev-parse --show-toplevel and the declared mount destination.

**Evidence.** [Primary research lead](https://github.com/devcontainers/spec/blob/main/docs/specs/devcontainerjson-reference.md). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Source reconciliation (2026-12-09).** [Inspected pinned source](https://github.com/devcontainers/spec/blob/c95ffeed1d059abfe9ffbe79762dc2fa4e7c2421/docs/specs/devcontainerjson-reference.md#L48-L62). The image/Dockerfile mount setting determines the source mount; workspaceFolder selects the path tools open. Compose handles mounts separately. This supports the documented mechanism, not a target execution or reader outcome.

**Related technique.** [identify remote and container user roles](identify-remote-and-container-user-roles.md). Filesystem location, not effective user identity.
