<!-- catalog
{
  "title": "Document telemetry transport and endpoint identity",
  "summary": "Name the selected protocol, endpoint and supported security configuration; distinguish a collector address from the application URL.",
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
  "use_when": "An exporter accepts multiple transport configurations."
}
-->

# Document telemetry transport and endpoint identity

**Use when.** An exporter accepts multiple transport configurations.

**Problem.** Selecting an incompatible transport or endpoint can prevent the exporter from reaching the intended collector.

**Practice.** Name the selected protocol, endpoint and supported security configuration; distinguish a collector address from the application URL.

**Example (illustrative).** A fixture exporter sends traces to its configured local collector.

**Limits.** Use a non-production collector and synthetic signals when testing. Sampling and delivery failure can limit evidence; redact credentials and sensitive payload attributes. The illustrative example is not an executed result.

**Result to check.** Inspect the actual endpoint and received test signal.

**Evidence.** [Primary research lead](https://opentelemetry.io/docs/concepts/). Proposed documentation adaptation, not an independently executed target check.
