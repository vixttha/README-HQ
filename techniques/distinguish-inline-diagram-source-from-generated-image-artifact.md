<!-- catalog
{
  "title": "Distinguish inline diagram source from generated image artifact",
  "summary": "Identify the authoritative diagram source and the route that regenerates the visual.",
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
  "use_when": "A repository publishes the same diagram in editable and rendered formats."
}
-->

# Distinguish inline diagram source from generated image artifact

**Use when.** A repository publishes the same diagram in editable and rendered formats.

**Problem.** Contributors change the image but leave editable source stale.

**Practice.** Identify the authoritative diagram source and the route that regenerates the visual.

**Example (illustrative).** The diagram source is maintained in a text file and exported to SVG for registry use.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Regenerate the exported image and compare it with the committed artifact.

**Evidence.** [Primary research lead](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
