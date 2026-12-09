<!-- catalog
{
  "title": "Document stylesheet origin precedence assumptions",
  "summary": "Explain which origin and importance govern intended overrides.",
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
  "use_when": "A theme competes with browser and user styles."
}
-->

# Document stylesheet origin precedence assumptions

**Use when.** A theme competes with browser and user styles.

**Problem.** A theme override can lose because origin or importance outranks its specificity.

**Practice.** Explain which origin and importance govern intended overrides.

**Example (illustrative).** User accessibility styles may override ordinary author styling.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Inspect computed styles with a test override.

**Evidence.** [Primary research lead](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Cascade/Introduction). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
