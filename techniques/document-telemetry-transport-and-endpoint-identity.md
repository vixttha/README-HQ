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

**Problem.** An exporter accepts multiple transport configurations. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Name the selected protocol, endpoint and supported security configuration; distinguish a collector address from the application URL.

**Example (illustrative).** A fixture exporter sends traces to its configured local collector.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect the actual endpoint and received test signal.

**Evidence.** [Primary research lead](https://opentelemetry.io/docs/concepts/). Proposed documentation adaptation, not an independently executed target check.
