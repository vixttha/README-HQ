<!-- catalog
{
  "title": "Document input following as shared dependency identity",
  "summary": "Identify intentionally shared input relationships and where they are recorded.",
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
  "use_when": "Several flake inputs depend on the same upstream source."
}
-->

# Document input following as shared dependency identity

**Use when.** Several flake inputs depend on the same upstream source.

**Problem.** Readers assume all inputs use one upstream revision automatically.

**Practice.** Identify intentionally shared input relationships and where they are recorded.

**Example (illustrative).** A tool input follows the main package collection instead of keeping a separate revision.

**Limits.** Use the supported Nix release, enabled features, system and exact lock revision. A development shell and built package prove different outcomes; do not update shared lock state during inspection. The example is illustrative, not an executed result.

**Result to check.** Inspect the locked input graph.

**Evidence.** [Primary research lead](https://nix.dev/concepts/flakes.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
