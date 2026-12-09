<!-- catalog
{
  "title": "Map docs edit link to source revision and path",
  "summary": "Configure the intended source route and verify the edit destination for a representative page.",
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
  "use_when": "A published guide offers an Edit this page link."
}
-->

# Map docs edit link to source revision and path

**Use when.** A published guide offers an Edit this page link.

**Problem.** The link points to a default branch or wrong source directory.

**Practice.** Configure the intended source route and verify the edit destination for a representative page.

**Example (illustrative).** A versioned guide points to the maintained source for that version.

**Limits.** Use the actual site configuration, plugins and renderer. A page missing from navigation may still exist; a local preview is not proof of correct public routes or edit destinations. The example is illustrative, not an executed result.

**Result to check.** Follow the generated edit link without editing and inspect its branch and file.

**Evidence.** [Primary research lead](https://www.mkdocs.org/user-guide/configuration/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
