<!-- catalog
{
  "title": "Publish webhook subscription event selection",
  "summary": "List required notifications and unsupported types.",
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
  "use_when": "An endpoint subscribes to selected event types."
}
-->

# Publish webhook subscription event selection

**Use when.** An endpoint subscribes to selected event types.

**Problem.** A missing subscription can silently omit a notification needed by the integration.

**Practice.** List required notifications and unsupported types.

**Example (illustrative).** A test integration subscribes only to relevant invoice events.

**Limits.** Match the actual event provider and API contract. Use signed synthetic events and isolated handlers; verify authenticity and duplicate/order handling without publishing secrets or triggering real business actions. The example is illustrative, not an executed result.

**Result to check.** Inspect test endpoint configuration.

**Evidence.** [Primary research lead](https://docs.stripe.com/webhooks). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
