<!-- catalog
{
  "title": "Document offline cross-reference inventory dependency",
  "summary": "Name the dependency and any maintained local inventory route.",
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
  "use_when": "A docs build fetches external reference inventories."
}
-->

# Document offline cross-reference inventory dependency

**Use when.** A docs build fetches external reference inventories.

**Problem.** An otherwise offline documentation preview fails because link resolution needs network access.

**Practice.** Name the dependency and any maintained local inventory route.

**Example (illustrative).** An offline fixture uses a previously staged inventory for the supported dependency.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Build under the stated network conditions and inspect unresolved-reference warnings.

**Evidence.** [Primary research lead](https://www.sphinx-doc.org/en/master/usage/extensions/intersphinx.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
