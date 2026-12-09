<!-- catalog
{
  "title": "Show hidden-file inclusion explicitly",
  "summary": "Name the hidden-file behavior and the supported opt-in when the reader needs those files.",
  "tasks": [
    "first-result"
  ],
  "tags": [
    "cli-search",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "observed",
  "status": "active",
  "use_when": "A search intentionally excludes hidden paths by default."
}
-->

# Show hidden-file inclusion explicitly

**Use when.** A search intentionally excludes hidden paths by default.

**Problem.** A default recursive search can miss hidden configuration files without signaling that its path scope was restricted.

**Practice.** Name the hidden-file behavior and the supported opt-in when the reader needs those files.

**Example (illustrative).** A normal search omits a hidden fixture; the documented inclusion mode finds it.

**Limits.** Hidden inclusion does not independently disable ignore rules or binary filtering. Do not search real secret files for an example. The example and proposed check are not target execution evidence.

**Result to check.** Create visible and hidden files with the same harmless marker; compare recursive searches with and without --hidden, then check an explicit hidden-file path.

**Evidence.** [Inspected pinned source documentation](https://github.com/BurntSushi/ripgrep/blob/3e85c6c148fdce38a99ceeb9d2780dc7b03b4a4f/GUIDE.md#L176-L202). Original documentation adaptation; target-specific effectiveness is unverified.

**Source reconciliation (2026-12-09).** The guide lists hidden-file filtering separately and documents --hidden as the opt-in. This supports the documented mechanism, not a target execution or reader outcome.

**Related technique.** [explain search exclusion precedence](explain-search-exclusion-precedence.md). Hidden-path visibility is distinct from ignore-rule precedence.
