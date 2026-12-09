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

**Limits.** Do not infer successful backend delivery from the presence of instrumentation. Verify the actual SDK, signal and exporter configuration. The example is illustrative, not an executed result.

**Result to check.** Run a harmless synthetic operation with instrumentation enabled and inspect a local test sink; then change only the authorized exporter destination and compare emitted versus delivered signals.

**Evidence.** [OpenTelemetry commit-pinned documentation](https://github.com/open-telemetry/opentelemetry.io/blob/183b94bdc77ff12a9da51b7aeb58eac2492d555c/content/en/docs/concepts/instrumentation/_index.md). Instrumentation produces telemetry while processing and exporting form separate parts of its delivery pipeline. Source mechanism inspected; target execution and README adoption remain unverified.
