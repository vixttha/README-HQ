<!-- catalog
{
  "title": "Explain cascade layer ordering contract",
  "summary": "Publish intended layer ordering for extension authors.",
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
  "use_when": "Styles use named cascade layers."
}
-->

# Explain cascade layer ordering contract

**Use when.** Styles use named cascade layers.

**Problem.** Extension styles can be placed in a layer that cannot override the intended defaults.

**Practice.** Publish intended layer ordering for extension authors.

**Example (illustrative).** Base rules precede component rules and application overrides.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Inspect a property declared in two layers.

**Evidence.** [Primary research lead](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Cascade/Introduction). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
