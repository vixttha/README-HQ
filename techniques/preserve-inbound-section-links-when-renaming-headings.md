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

**Result to check.** Open the old permalink fragment in the rendered README.

**Evidence.** [Primary research lead](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
