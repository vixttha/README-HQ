<!-- catalog
{
  "title": "Distinguish development shell from installed artifact",
  "summary": "Document separate environment entry and package build routes.",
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
  "use_when": "A flake exposes a development environment and a distributable package."
}
-->

# Distinguish development shell from installed artifact

**Use when.** A flake exposes a development environment and a distributable package.

**Problem.** A successful development-shell command does not prove the package is built.

**Practice.** Document separate environment entry and package build routes.

**Example (illustrative).** The dev shell includes formatting tools while the package output contains the application.

**Limits.** Use the supported Nix release, enabled features, system and exact lock revision. A development shell and built package prove different outcomes; do not update shared lock state during inspection. The example is illustrative, not an executed result.

**Result to check.** Enter the shell and build the package independently.

**Evidence.** [Primary research lead](https://nix.dev/concepts/flakes.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
