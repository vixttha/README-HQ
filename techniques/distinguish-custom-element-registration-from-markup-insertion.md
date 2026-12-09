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

**Limits.** Use the actual component registration and supported browser. Attributes and properties may differ in type and timing; inspect lifecycle behavior on a disposable element rather than assuming framework equivalence. The example is illustrative, not an executed result.

**Result to check.** Inspect the element before and after definition.

**Evidence.** [Primary research lead](https://developer.mozilla.org/en-US/docs/Web/API/Web_Components/Using_custom_elements). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
