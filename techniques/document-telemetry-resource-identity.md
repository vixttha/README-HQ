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

**Limits.** Do not assume a service name alone identifies a unique instance. Do not add personal or secret values to resource attributes. The example is illustrative, not an executed result.

**Result to check.** Emit synthetic signals from two fixture instances with documented service and environment attributes. Inspect the exported resource fields and verify the backend can distinguish both instances.

**Evidence.** [OpenTelemetry commit-pinned documentation](https://github.com/open-telemetry/opentelemetry.io/blob/183b94bdc77ff12a9da51b7aeb58eac2492d555c/content/en/docs/concepts/resources/index.md). Resource attributes associate telemetry with the entity producing it. Source mechanism inspected; target execution and README adoption remain unverified.
