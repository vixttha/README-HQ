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

**Limits.** Process inheritance and host implementation matter; do not print actual secret values or claim tool-only variables reach every service. The example and proposed check are not target execution evidence.

**Result to check.** Set a harmless sentinel in each scope; compare a tool terminal and a separately launched container-level process without dumping secrets.

**Evidence.** [Primary research lead](https://github.com/devcontainers/spec/blob/main/docs/specs/devcontainerjson-reference.md). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Source reconciliation (2026-12-09).** [Inspected pinned source](https://github.com/devcontainers/spec/blob/c95ffeed1d059abfe9ffbe79762dc2fa4e7c2421/docs/specs/devcontainerjson-reference.md#L15-L16). containerEnv is container-wide; remoteEnv affects supporting tools and subprocesses rather than the container as a whole. This supports the documented mechanism, not a target execution or reader outcome.

**Related technique.** [document rebuild versus restart effects](document-rebuild-versus-restart-effects.md). Process scope, not rebuild requirements.
