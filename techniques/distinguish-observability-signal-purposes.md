<!-- catalog
{
  "title": "Distinguish observability signal purposes",
  "summary": "Explain which operational questions each actually supported signal answers and link the applicable inspection route.",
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
  "use_when": "A product emits metrics, logs and traces."
}
-->

# Distinguish observability signal purposes

**Use when.** A product emits metrics, logs and traces.

**Problem.** A product emits metrics, logs and traces. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Explain which operational questions each actually supported signal answers and link the applicable inspection route.

**Example (illustrative).** A metric summarizes request rate while a trace follows an individual request.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Locate each supported signal for the same disposable request.

**Evidence.** [Primary research lead](https://opentelemetry.io/docs/concepts/). Proposed documentation adaptation, not an independently executed target check.
