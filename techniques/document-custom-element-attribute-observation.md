<!-- catalog
{
  "title": "Document custom element attribute observation",
  "summary": "List observed attributes separately from internal state.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "custom-elements",
    "research-expansion",
    "expansion-v019"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A component reacts to selected attribute changes."
}
-->

# Document custom element attribute observation

**Use when.** A component reacts to selected attribute changes.

**Problem.** Readers may misinterpret this behavior when its contract is not stated.

**Practice.** List observed attributes separately from internal state.

**Example (illustrative).** Changing a theme attribute updates the widget.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Modify each documented attribute in a fixture.

**Evidence.** [Primary research lead](https://developer.mozilla.org/en-US/docs/Web/API/Web_Components/Using_custom_elements). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
