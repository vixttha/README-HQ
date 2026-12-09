<!-- catalog
{
  "title": "Document flake input lock revision inspection",
  "summary": "Link the lock and show how to inspect the exact input identity used for a build.",
  "tasks": [
    "quickstart",
    "verification"
  ],
  "tags": [
    "nix-flakes",
    "research-expansion",
    "expansion-v016"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A project uses mutable source declarations resolved by a lock file."
}
-->

# Document flake input lock revision inspection

**Use when.** A project uses mutable source declarations resolved by a lock file.

**Problem.** Readers cite the input URL without identifying its resolved source revision.

**Practice.** Link the lock and show how to inspect the exact input identity used for a build.

**Example (illustrative).** A dependency branch is resolved to a specific revision in the committed lock.

**Limits.** Use the supported Nix release, enabled features, system and exact lock revision. A development shell and built package prove different outcomes; do not update shared lock state during inspection. The example is illustrative, not an executed result.

**Result to check.** Inspect the lock and compare it to the build's input metadata.

**Evidence.** [Primary research lead](https://nix.dev/concepts/flakes.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
