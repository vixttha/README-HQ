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

**Limits.** Use a non-production collector and synthetic signals when testing. Sampling and delivery failure can limit evidence; redact credentials and sensitive payload attributes. The illustrative example is not an executed result.

**Result to check.** Inspect a dummy event before and after the configured filtering stage.

**Evidence.** [Primary research lead](https://opentelemetry.io/docs/concepts/). Proposed documentation adaptation, not an independently executed target check.
