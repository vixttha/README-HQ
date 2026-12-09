<!-- catalog
{
  "title": "Describe the reader goal rather than input device",
  "summary": "Use action words appropriate to the control rather than assuming a mouse gesture unless the gesture is essential.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "accessibility",
    "research-expansion",
    "a11y"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "An instruction can be performed with multiple input methods."
}
-->

# Describe the reader goal rather than input device

**Use when.** An instruction can be performed with multiple input methods.

**Problem.** A reader using keyboard, touch or assistive input may be excluded by instructions that assume a mouse.

**Practice.** Use action words appropriate to the control rather than assuming a mouse gesture unless the gesture is essential.

**Example (illustrative).** Choose Save rather than click Save when keyboard operation is also supported.

**Limits.** Some operations depend on a particular gesture or input path. Name it accurately when necessary and do not promise alternative controls that are unavailable. The example is illustrative, not an executed result.

**Result to check.** Identify the intended action and test the supported non-pointer route alongside the usual pointer route in a fixture. Compare the documented action with the actual result.

**Evidence.** [Google developer documentation style guide](https://developers.google.com/style/ui-elements). Goal-oriented instructions can avoid unnecessary device-specific gestures; some tasks still require explicit interaction detail. Live guidance inspected; target execution and README adoption remain unverified.
