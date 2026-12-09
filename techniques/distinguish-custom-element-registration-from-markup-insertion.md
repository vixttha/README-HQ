<!-- catalog
{
  "title": "Distinguish custom element registration from markup insertion",
  "summary": "Describe when inserted markup gains its custom behavior.",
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
  "use_when": "A web component is defined asynchronously."
}
-->

# Distinguish custom element registration from markup insertion

**Use when.** A web component is defined asynchronously.

**Problem.** A tag may exist before registration, so calling its custom methods too early can fail.

**Practice.** Describe when inserted markup gains its custom behavior.

**Example (illustrative).** A widget upgrades after its module defines the tag.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Inspect the element before and after definition.

**Evidence.** [Primary research lead](https://developer.mozilla.org/en-US/docs/Web/API/Web_Components/Using_custom_elements). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
