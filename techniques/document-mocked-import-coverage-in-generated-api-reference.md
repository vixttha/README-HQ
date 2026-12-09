<!-- catalog
{
  "title": "Document mocked import coverage in generated API reference",
  "summary": "Name mocked imports and distinguish documentation generation from integration testing.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "sphinx-autodoc",
    "research-expansion",
    "expansion-v016",
    "documentation"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "Documentation builds substitute unavailable optional dependencies."
}
-->

# Document mocked import coverage in generated API reference

**Use when.** Documentation builds substitute unavailable optional dependencies.

**Problem.** Readers treat generated documentation as proof the optional native integration loaded.

**Practice.** Name mocked imports and distinguish documentation generation from integration testing.

**Example (illustrative).** The reference builds with a mocked optional accelerator package.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Inspect the docs configuration and run integration checks separately where supported.

**Evidence.** [Primary research lead](https://www.sphinx-doc.org/en/master/usage/extensions/autodoc.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
