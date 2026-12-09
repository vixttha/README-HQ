<!-- catalog
{
  "title": "Disambiguate local and external reference targets",
  "summary": "Qualify the intended target and label the dependency when linking across projects.",
  "tasks": [
    "navigation"
  ],
  "tags": [
    "sphinx-links",
    "research-expansion",
    "expansion-v016",
    "documentation"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "Local and dependency docs contain similarly named objects."
}
-->

# Disambiguate local and external reference targets

**Use when.** Local and dependency docs contain similarly named objects.

**Problem.** Automatic cross-reference resolution chooses an unintended definition.

**Practice.** Qualify the intended target and label the dependency when linking across projects.

**Example (illustrative).** A local Client type is distinguished from the dependency's Client type.

**Limits.** Match the Sphinx extension and dependency reference versions. Check generated targets and offline inventory availability; an external link resolving today does not prove compatibility with another release. The example is illustrative, not an executed result.

**Result to check.** Inspect both generated links and their destination definitions.

**Evidence.** [Primary research lead](https://www.sphinx-doc.org/en/master/usage/extensions/intersphinx.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
