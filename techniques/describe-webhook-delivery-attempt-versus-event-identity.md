<!-- catalog
{
  "title": "Describe webhook delivery attempt versus event identity",
  "summary": "Document which identity associates repeated deliveries with one event.",
  "tasks": [
    "handoff",
    "verification",
    "first-result"
  ],
  "tags": [
    "webhooks",
    "research-expansion",
    "expansion-v019",
    "api"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A notification can be retried."
}
-->

# Describe webhook delivery attempt versus event identity

**Use when.** A notification can be retried.

**Problem.** Counting every delivery as a new event can repeat a state-changing action after a retry.

**Practice.** Document which identity associates repeated deliveries with one event.

**Example (illustrative).** A retry retains the original event ID.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Replay the test event and inspect deduplication.

**Evidence.** [Primary research lead](https://docs.stripe.com/webhooks). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
