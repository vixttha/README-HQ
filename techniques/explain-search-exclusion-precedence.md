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

**Problem.** A match may be absent because conflicting ignore rules excluded its path, not because the pattern was wrong.

**Practice.** Name supported exclusion sources and their precedence for a representative conflicting rule.

**Example (illustrative).** A project-local ignore rule and a global ignore rule may affect the same fixture.

**Limits.** Rule nesting and explicit command flags can change the effective path set; keep the example confined to a known directory. The example and proposed check are not target execution evidence.

**Result to check.** In a disposable Git fixture place a marker in a file excluded by .gitignore, override it using .ignore, and compare with a conflicting .rgignore rule; inspect rg --files.

**Evidence.** [Inspected pinned source documentation](https://github.com/BurntSushi/ripgrep/blob/3e85c6c148fdce38a99ceeb9d2780dc7b03b4a4f/GUIDE.md#L176-L202). Original documentation adaptation; target-specific effectiveness is unverified.

**Source reconciliation (2026-12-09).** The guide orders .rgignore above .ignore above gitignore for conflicting rules. This supports the documented mechanism, not a target execution or reader outcome.

**Related technique.** [show hidden file inclusion explicitly](show-hidden-file-inclusion-explicitly.md). Ignore-rule precedence is distinct from hidden-path filtering.
