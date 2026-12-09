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

**Problem.** Telemetry without resource identity can be attributed to the wrong service, environment or release.

**Practice.** Name the actual service and environment identity attributes used to distinguish sources.

**Example (illustrative).** A test service has a stable service name and a distinct instance identifier.

**Limits.** Use a non-production collector and synthetic signals when testing. Sampling and delivery failure can limit evidence; redact credentials and sensitive payload attributes. The illustrative example is not an executed result.

**Result to check.** Inspect emitted fixture resource attributes.

**Evidence.** [Primary research lead](https://opentelemetry.io/docs/concepts/). Proposed documentation adaptation, not an independently executed target check.
