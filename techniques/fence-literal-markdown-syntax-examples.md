<!-- catalog
{
  "title": "Fence literal Markdown syntax examples",
  "summary": "Choose a fence longer than any literal fence inside the example or use an appropriate alternate fence.",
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
  "use_when": "A guide teaches Markdown or includes nested documentation source."
}
-->

# Fence literal Markdown syntax examples

**Use when.** A guide teaches Markdown or includes nested documentation source.

**Problem.** The outer fence closes prematurely and renders the sample as instructions.

**Practice.** Choose a fence longer than any literal fence inside the example or use an appropriate alternate fence.

**Example (illustrative).** A four-backtick outer fence contains a three-backtick sample.

**Limits.** Check the longest delimiter sequence in the example and renderer support. Highlighting alone does not prove literal preservation. This proposed check is not execution evidence.

**Result to check.** Render a literal Markdown sample containing a triple-backtick fence inside a longer outer fence; compare the copied source with the fixture.

**Evidence.** [Inspected pinned documentation](https://github.com/github/docs/blob/f8cddd70cbdf4ea08e5858cb71a7ebae0634e0f6/content/get-started/writing-on-github/working-with-advanced-formatting/creating-and-highlighting-code-blocks.md#L35-L45). GitHub documents a four-backtick enclosure for displaying literal triple backticks. Target-specific effectiveness remains unverified.
