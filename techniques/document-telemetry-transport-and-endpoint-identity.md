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

**Limits.** Do not confuse an application URL with its collector endpoint or assume gRPC and HTTP endpoint path handling is identical. The example is illustrative, not an executed result.

**Result to check.** Inspect the effective test exporter protocol, endpoint and TLS settings, using a local authorized receiver. Send a synthetic signal and verify receipt by the intended receiver without exposing headers or credentials.

**Evidence.** [OpenTelemetry commit-pinned documentation](https://github.com/open-telemetry/opentelemetry-specification/blob/d3b3d66813f3aa0ca7206eb5a58e366cabfbe492/specification/protocol/exporter.md#configuration-options). OTLP exporters distinguish protocol, endpoint and related transport settings; per-signal configuration may override common settings. Source mechanism inspected; target execution and README adoption remain unverified.
