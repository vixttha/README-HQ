<!-- catalog
{
  "title": "Architecture or flow diagram",
  "summary": "Show component relationships or the order of steps.",
  "tasks": [
    "demo"
  ],
  "tags": [
    "demos"
  ],
  "aliases": [
    "system diagram"
  ],
  "evidence": "observed",
  "status": "active",
  "use_when": "A system or workflow is hard to follow from prose alone."
}
-->

# Architecture or flow diagram

**Use when.** A system or workflow is hard to follow from prose alone.

**Reader task.** Demos and visuals.

**Problem.** Readers can misinterpret component dependencies or execution order when those relationships are only described in scattered prose.

**Practice.** Use a small labeled flow whose arrows have a stated meaning. Put the same essential relationship in prose so the diagram is not the sole source of instructions. Prefer a functional diagram over invented branding.

**Example.** Code Stack connects a pinned repository to its analysis stage and three output artifacts; the adjacent sentence describes the same flow.

**Limits.** Do not infer runtime dependency from a visual grouping. Check arrows against the actual implementation.

**Result to check.** The diagram agrees with the actual sequence and the text path explains it without the image.

**Evidence.** Observed in the [pinned Code Stack diagram](https://github.com/vixttha/Code-Stack/blob/4a94d861e99355f4bc6f809a4190a933b532c65b/README.md#how-code-stack-works). Source inspection establishes the documented representation, not runtime execution.
