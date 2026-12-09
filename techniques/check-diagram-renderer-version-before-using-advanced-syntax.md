<!-- catalog
{
  "title": "Check diagram renderer version before using advanced syntax",
  "summary": "Test the actual host's supported renderer and simplify unsupported constructs.",
  "tasks": [
    "demo"
  ],
  "tags": [
    "github-diagrams",
    "research-expansion",
    "expansion-v016",
    "git",
    "github"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A README embeds a Mermaid diagram."
}
-->

# Check diagram renderer version before using advanced syntax

**Use when.** A README embeds a Mermaid diagram.

**Problem.** A locally working diagram uses syntax unsupported by the publishing host.

**Practice.** Test the actual host's supported renderer and simplify unsupported constructs.

**Example (illustrative).** A workflow diagram uses constructs verified in the repository's rendered view.

**Limits.** Check the exact renderer and supported diagram syntax on the destination host. Retain the editable source where applicable; a rendered picture cannot verify that a diagram's architectural claims are true. The example is illustrative, not an executed result.

**Result to check.** Open the committed diagram in the target host and confirm rendering.

**Evidence.** [Primary research lead](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
