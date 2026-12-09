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

**Limits.** Account names alone do not establish privileges or host UID mapping. Do not change permissions of real user files for a demonstration. The example and proposed check are not target execution evidence.

**Result to check.** Run id in the tool terminal and a container-level process using the supported host interface; inspect ownership of a disposable bind-mounted file.

**Evidence.** [Primary research lead](https://github.com/devcontainers/spec/blob/main/docs/specs/devcontainerjson-reference.md). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Source reconciliation (2026-12-09).** [Inspected pinned source](https://github.com/devcontainers/spec/blob/c95ffeed1d059abfe9ffbe79762dc2fa4e7c2421/docs/specs/devcontainerjson-reference.md#L17-L19). remoteUser affects supporting tools and subprocesses; containerUser sets the container-wide user, with Linux UID/GID adjustment separately configurable. This supports the documented mechanism, not a target execution or reader outcome.

**Related technique.** [describe workspace mount and working directory](describe-workspace-mount-and-working-directory.md). Identity and ownership, not filesystem path selection.
