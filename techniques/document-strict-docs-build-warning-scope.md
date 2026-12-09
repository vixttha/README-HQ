<!-- catalog
{
  "title": "Document strict docs build warning scope",
  "summary": "Show the strict build invocation and which warning families the project checks.",
  "tasks": [
    "navigation"
  ],
  "tags": [
    "mkdocs-navigation",
    "research-expansion",
    "expansion-v016",
    "documentation"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A documentation build can treat warnings as failures."
}
-->

# Document strict docs build warning scope

**Use when.** A documentation build can treat warnings as failures.

**Problem.** Readers confuse successful preview with clean publication validation.

**Practice.** Show the strict build invocation and which warning families the project checks.

**Example (illustrative).** A broken relative reference fails the publication check but a normal preview can still start.

**Limits.** Use the actual site configuration, plugins and renderer. A page missing from navigation may still exist; a local preview is not proof of correct public routes or edit destinations. The example is illustrative, not an executed result.

**Result to check.** Build a harmless broken-link fixture and confirm strict failure.

**Evidence.** [Primary research lead](https://www.mkdocs.org/user-guide/configuration/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
