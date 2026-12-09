<!-- catalog
{
  "title": "Explain custom element connection callback recurrence",
  "summary": "Describe repeated setup and cleanup expectations.",
  "tasks": [
    "handoff",
    "quickstart"
  ],
  "tags": [
    "custom-elements",
    "research-expansion",
    "expansion-v019",
    "web-app",
    "javascript"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A component can be detached and reattached."
}
-->

# Explain custom element connection callback recurrence

**Use when.** A component can be detached and reattached.

**Problem.** Reattaching a component can register duplicate listeners when callbacks are treated as one-time initialization.

**Practice.** Describe repeated setup and cleanup expectations.

**Example (illustrative).** A widget reconnected to the DOM restores its listeners.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Detach and reconnect it and inspect behavior.

**Evidence.** [Primary research lead](https://developer.mozilla.org/en-US/docs/Web/API/Web_Components/Using_custom_elements). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
