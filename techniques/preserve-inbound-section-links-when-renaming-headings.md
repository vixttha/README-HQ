<!-- catalog
{
  "title": "Preserve inbound section links when renaming headings",
  "summary": "Identify relied-on fragments and retain an intentional compatible anchor when supported.",
  "tasks": [
    "navigation"
  ],
  "tags": [
    "markdown-authoring",
    "research-expansion",
    "expansion-v016",
    "documentation"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A maintained README has externally linked headings."
}
-->

# Preserve inbound section links when renaming headings

**Use when.** A maintained README has externally linked headings.

**Problem.** Renaming a heading breaks existing reader entry points.

**Practice.** Identify relied-on fragments and retain an intentional compatible anchor when supported.

**Example (illustrative).** A renamed setup heading retains a stable old link target.

**Limits.** Render on each intended Markdown host. Anchor IDs, extension syntax, table escaping and line breaks vary by renderer; preserve essential text and links in a portable form. The example is illustrative, not an executed result.

**Result to check.** Capture a representative existing fragment at the original fixture revision. Rename the heading in a disposable copy, preserve a compatible anchor if the renderer supports it, and verify both the old incoming link and new fragment. Record unsupported compatibility rather than promising it.

**Evidence.** [GitHub Docs pinned custom-anchor and section-link guidance](https://github.com/github/docs/blob/f8cddd70cbdf4ea08e5858cb71a7ebae0634e0f6/content/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax.md#custom-anchors). GitHub supports explicit anchors and notes that edited or reordered headings can change generated fragments. Commit-pinned source inspected; target execution and README adoption remain unverified.

**Related technique.** [section deep links](section-deep-links.md). The general technique creates a targeted navigation route; this maintenance specialization preserves an already shared destination when the heading changes.
