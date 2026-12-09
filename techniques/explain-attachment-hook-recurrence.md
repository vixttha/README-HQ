<!-- catalog
{
  "title": "Explain attachment hook recurrence",
  "summary": "Describe attachment hooks as recurring and make commands idempotent.",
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
  "use_when": "An editor reconnects repeatedly."
}
-->

# Explain attachment hook recurrence

**Use when.** An editor reconnects repeatedly.

**Problem.** Setup repeats expensive operations.

**Practice.** Describe attachment hooks as recurring and make commands idempotent.

**Example (illustrative).** A postAttachCommand prints workspace status.

**Limits.** Multiple tools may attach; do not assume a single event or put destructive non-idempotent setup in a recurring hook. The example and proposed check are not target execution evidence.

**Result to check.** Attach twice to a disposable container without restarting it; use an idempotent fixture marker and distinguish attachment events from starts.

**Evidence.** [Primary research lead](https://github.com/devcontainers/spec/blob/main/docs/specs/devcontainerjson-reference.md). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Source reconciliation (2026-12-09).** [Inspected pinned source](https://github.com/devcontainers/spec/blob/c95ffeed1d059abfe9ffbe79762dc2fa4e7c2421/docs/specs/devcontainerjson-reference.md#L73-L77). postStartCommand runs at container start; postAttachCommand runs on each successful tool attachment. This supports the documented mechanism, not a target execution or reader outcome.

**Related technique.** [distinguish host initialization from container setup](distinguish-host-initialization-from-container-setup.md). Recurring tool attachment, not host versus container setup.
