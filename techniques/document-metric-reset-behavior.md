<!-- catalog
{
  "title": "Document metric reset behavior",
  "summary": "Explain the reset condition and the supported interpretation across process lifetimes.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "metrics",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "An accumulating metric can reset when its process restarts."
}
-->

# Document metric reset behavior

**Use when.** An accumulating metric can reset when its process restarts.

**Problem.** An accumulating metric can reset when its process restarts. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Explain the reset condition and the supported interpretation across process lifetimes.

**Example (illustrative).** A fixture counter restarts at its initial value after restarting the test process.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect the counter before and after a controlled restart.

**Evidence.** [Primary research lead](https://prometheus.io/docs/practices/instrumentation/). Proposed documentation adaptation, not an independently executed target check.
