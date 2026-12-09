<!-- catalog
{
  "title": "Document flake output selection by system and attribute",
  "summary": "Name the supported system and exact output attribute for each entry point.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "nix-flakes",
    "research-expansion",
    "expansion-v016"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A flake exposes multiple packages or development shells."
}
-->

# Document flake output selection by system and attribute

**Use when.** A flake exposes multiple packages or development shells.

**Problem.** Readers invoke an output unavailable on their host.

**Practice.** Name the supported system and exact output attribute for each entry point.

**Example (illustrative).** A Linux user selects the documented default package while another platform uses its supported output.

**Limits.** Use the supported Nix release, enabled features, system and exact lock revision. A development shell and built package prove different outcomes; do not update shared lock state during inspection. The example is illustrative, not an executed result.

**Result to check.** Inspect flake outputs and build the stated fixture.

**Evidence.** [Primary research lead](https://nix.dev/concepts/flakes.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
