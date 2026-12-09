<!-- catalog
{
  "title": "Document telemetry resource identity",
  "summary": "Name the actual service and environment identity attributes used to distinguish sources.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "telemetry",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "An observability backend receives data from several service instances."
}
-->

# Document telemetry resource identity

**Use when.** An observability backend receives data from several service instances.

**Problem.** An observability backend receives data from several service instances. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Name the actual service and environment identity attributes used to distinguish sources.

**Example (illustrative).** A test service has a stable service name and a distinct instance identifier.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect emitted fixture resource attributes.

**Evidence.** [Primary research lead](https://opentelemetry.io/docs/concepts/). Proposed documentation adaptation, not an independently executed target check.
