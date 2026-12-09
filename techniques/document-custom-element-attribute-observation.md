<!-- catalog
{
  "title": "Document custom element attribute observation",
  "summary": "List observed attributes separately from internal state.",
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
  "use_when": "A component reacts to selected attribute changes."
}
-->

# Document custom element attribute observation

**Use when.** A component reacts to selected attribute changes.

**Problem.** Changing an unobserved attribute may not update the component as a consumer expects.

**Practice.** List observed attributes separately from internal state.

**Example (illustrative).** Changing a theme attribute updates the widget.

**Limits.** Use the actual component registration and supported browser. Attributes and properties may differ in type and timing; inspect lifecycle behavior on a disposable element rather than assuming framework equivalence. The example is illustrative, not an executed result.

**Result to check.** Modify each documented attribute in a fixture.

**Evidence.** [Primary research lead](https://developer.mozilla.org/en-US/docs/Web/API/Web_Components/Using_custom_elements). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
