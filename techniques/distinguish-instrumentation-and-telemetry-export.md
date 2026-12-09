<!-- catalog
{
  "title": "Distinguish instrumentation and telemetry export",
  "summary": "Explain which instrumentation creates signals and which exporter sends them to the chosen backend.",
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
  "use_when": "Code is instrumented independently of its configured destination."
}
-->

# Distinguish instrumentation and telemetry export

**Use when.** Code is instrumented independently of its configured destination.

**Problem.** Instrumented code may generate telemetry locally without any successful delivery to the configured backend.

**Practice.** Explain which instrumentation creates signals and which exporter sends them to the chosen backend.

**Example (illustrative).** A fixture creates spans locally before export configuration is enabled.

**Limits.** Use a non-production collector and synthetic signals when testing. Sampling and delivery failure can limit evidence; redact credentials and sensitive payload attributes. The illustrative example is not an executed result.

**Result to check.** Observe signal creation and delivery separately.

**Evidence.** [Primary research lead](https://opentelemetry.io/docs/concepts/). Proposed documentation adaptation, not an independently executed target check.
