<!-- catalog
{
  "title": "Distinguish alert condition from incident conclusion",
  "summary": "State the actual triggering condition and the investigation route; do not label every alert a proven outage.",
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
  "use_when": "A monitoring alert evaluates a threshold."
}
-->

# Distinguish alert condition from incident conclusion

**Use when.** A monitoring alert evaluates a threshold.

**Problem.** A monitoring alert evaluates a threshold. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** State the actual triggering condition and the investigation route; do not label every alert a proven outage.

**Example (illustrative).** A high-latency alert indicates its threshold was exceeded under the defined query.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect the alert expression and reproduce its trigger with synthetic data.

**Evidence.** [Primary research lead](https://prometheus.io/docs/practices/instrumentation/). Proposed documentation adaptation, not an independently executed target check.
