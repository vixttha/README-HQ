<!-- catalog
{
  "title": "Document rebuild versus restart effects",
  "summary": "Identify changes requiring rebuild and state what persists.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "devcontainer-lifecycle",
    "research-expansion",
    "expansion-v017"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "Container configuration changes require different actions."
}
-->

# Document rebuild versus restart effects

**Use when.** Container configuration changes require different actions.

**Problem.** Readers restart when a rebuild is necessary.

**Practice.** Identify changes requiring rebuild and state what persists.

**Example (illustrative).** A Dockerfile change requires a rebuild.

**Limits.** Exact rebuild commands and data persistence depend on the implementation and mounts. Do not guarantee persistence of container-local files. The example and proposed check are not target execution evidence.

**Result to check.** Change a nonsecret containerEnv value in a disposable workspace and compare a restart with recreation/rebuild; inspect the value in a new process.

**Evidence.** [Primary research lead](https://github.com/devcontainers/spec/blob/main/docs/specs/devcontainerjson-reference.md). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Source reconciliation (2026-12-09).** [Inspected pinned source](https://github.com/devcontainers/spec/blob/c95ffeed1d059abfe9ffbe79762dc2fa4e7c2421/docs/specs/devcontainerjson-reference.md#L15-L16). The reference specifically identifies containerEnv as static for a container lifetime, requiring rebuild to update; remoteEnv can change without full rebuild. This supports the documented mechanism, not a target execution or reader outcome.

**Related technique.** [separate remote from container environment variables](separate-remote-from-container-environment-variables.md). Lifecycle needed to apply changed configuration, rather than process visibility of variables.
