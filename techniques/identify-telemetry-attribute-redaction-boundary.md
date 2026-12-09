<!-- catalog
{
  "title": "Identify telemetry attribute redaction boundary",
  "summary": "Name where redaction occurs and which other processing stages may see original values; use synthetic examples only.",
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
  "use_when": "An observability pipeline filters sensitive attributes."
}
-->

# Identify telemetry attribute redaction boundary

**Use when.** An observability pipeline filters sensitive attributes.

**Problem.** Sensitive attributes can enter telemetry before export unless the actual collection and redaction boundary is understood.

**Practice.** Name where redaction occurs and which other processing stages may see original values; use synthetic examples only.

**Example (illustrative).** An exporter removes a test credential-like field before forwarding.

**Limits.** Never use actual secrets or personal information for a redaction test. Collector-side filtering does not prevent upstream collection or other configured exports. The example is illustrative, not an executed result.

**Result to check.** Insert a harmless synthetic marker in a disposable telemetry attribute, inspect authorized pre- and post-redaction fixture sinks, and confirm the marker is absent from the intended export and retained test artifacts.

**Evidence.** [OpenTelemetry commit-pinned documentation](https://github.com/open-telemetry/opentelemetry.io/blob/183b94bdc77ff12a9da51b7aeb58eac2492d555c/content/en/docs/security/handling-sensitive-data.md#protecting-sensitive-data). Sensitive-data minimization and processing require understanding where attributes are collected, transformed and exported. Source mechanism inspected; target execution and README adoption remain unverified.
