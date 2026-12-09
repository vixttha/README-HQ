<!-- catalog
{
  "title": "Separate remote from container environment variables",
  "summary": "Document the scope of each variable injection mechanism.",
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
  "use_when": "Settings have distinct process scopes."
}
-->

# Separate remote from container environment variables

**Use when.** Settings have distinct process scopes.

**Problem.** A service cannot see editor-specific variables.

**Practice.** Document the scope of each variable injection mechanism.

**Example (illustrative).** remoteEnv configures editor subprocesses.

**Limits.** Use the implementation and configuration of the supported development container host. Lifecycle hooks and rebuilds can have different ownership, recurrence and persistence; verify a fresh container without production credentials. The example is illustrative, not an executed result.

**Result to check.** Inspect variables in the intended process only.

**Evidence.** [Primary research lead](https://github.com/devcontainers/spec/blob/main/docs/specs/devcontainerjson-reference.md). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Source reconciliation (2026-12-08).** [containerEnv and remoteEnv](https://github.com/devcontainers/spec/blob/c95ffeed1d059abfe9ffbe79762dc2fa4e7c2421/docs/specs/devcontainerjson-reference.md#L15-L16). The reference describes container-wide and tool-process environment scopes separately. Observed in pinned source documentation; reader outcome not executed.
