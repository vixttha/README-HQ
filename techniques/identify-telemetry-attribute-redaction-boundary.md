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

**Problem.** An observability pipeline filters sensitive attributes. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Name where redaction occurs and which other processing stages may see original values; use synthetic examples only.

**Example (illustrative).** An exporter removes a test credential-like field before forwarding.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect a dummy event before and after the configured filtering stage.

**Evidence.** [Primary research lead](https://opentelemetry.io/docs/concepts/). Proposed documentation adaptation, not an independently executed target check.
