<!-- catalog
{
  "title": "Differentiate selector specificity from earlier cascade decisions",
  "summary": "Describe layer or origin decisions before specificity.",
  "tasks": [
    "handoff",
    "quickstart"
  ],
  "tags": [
    "css-cascade",
    "research-expansion",
    "expansion-v019",
    "web-app",
    "javascript"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A CSS override loses despite a more specific selector."
}
-->

# Differentiate selector specificity from earlier cascade decisions

**Use when.** A CSS override loses despite a more specific selector.

**Problem.** Increasing specificity cannot fix an override that loses at an earlier cascade stage.

**Practice.** Describe layer or origin decisions before specificity.

**Example (illustrative).** An override in an earlier layer loses to a later applicable rule.

**Limits.** Check the actual stylesheet origin, importance, layer, specificity and source order in the target browser. A more specific selector does not necessarily win an earlier cascade decision. The example is illustrative, not an executed result.

**Result to check.** Inspect the winning declaration in browser tools.

**Evidence.** [Primary research lead](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Cascade/Introduction). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
