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

**Problem.** Code is instrumented independently of its configured destination. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Explain which instrumentation creates signals and which exporter sends them to the chosen backend.

**Example (illustrative).** A fixture creates spans locally before export configuration is enabled.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Observe signal creation and delivery separately.

**Evidence.** [Primary research lead](https://opentelemetry.io/docs/concepts/). Proposed documentation adaptation, not an independently executed target check.
