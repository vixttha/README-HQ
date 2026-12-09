<!-- catalog
{
  "title": "Separate custom element property input from attribute syntax",
  "summary": "Show which inputs can be serialized in HTML and which require code.",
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
  "use_when": "A component supports structured JavaScript properties."
}
-->

# Separate custom element property input from attribute syntax

**Use when.** A component supports structured JavaScript properties.

**Problem.** Serializing a structured property into an HTML attribute can change its type or lose fields.

**Practice.** Show which inputs can be serialized in HTML and which require code.

**Example (illustrative).** A settings object is assigned through a property.

**Limits.** Use the actual component registration and supported browser. Attributes and properties may differ in type and timing; inspect lifecycle behavior on a disposable element rather than assuming framework equivalence. The example is illustrative, not an executed result.

**Result to check.** Compare attribute and property examples.

**Evidence.** [Primary research lead](https://developer.mozilla.org/en-US/docs/Web/API/Web_Components/Using_custom_elements). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
