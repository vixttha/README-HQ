<!-- catalog
{
  "title": "Explain search exclusion precedence",
  "summary": "Name supported exclusion sources and their precedence for a representative conflicting rule.",
  "tasks": [
    "first-result"
  ],
  "tags": [
    "cli-search",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "Search results depend on multiple exclusion sources."
}
-->

# Explain search exclusion precedence

**Use when.** Search results depend on multiple exclusion sources.

**Problem.** Search results depend on multiple exclusion sources. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Name supported exclusion sources and their precedence for a representative conflicting rule.

**Example (illustrative).** A project-local ignore rule and a global ignore rule may affect the same fixture.

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** Use a controlled directory and compare the documented rule precedence.

**Evidence.** [Primary research lead](https://github.com/BurntSushi/ripgrep/blob/master/GUIDE.md). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.
