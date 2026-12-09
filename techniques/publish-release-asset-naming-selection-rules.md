<!-- catalog
{
  "title": "Publish release asset naming selection rules",
  "summary": "Map artifact naming fields to platform and architecture.",
  "tasks": [
    "handoff",
    "navigation"
  ],
  "tags": [
    "github-releases",
    "research-expansion",
    "expansion-v0110",
    "git",
    "github",
    "release-management"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "Several release artifacts target different environments."
}
-->

# Publish release asset naming selection rules

**Use when.** Several release artifacts target different environments.

**Problem.** Consumers cannot choose the appropriate download.

**Practice.** Map artifact naming fields to platform and architecture.

**Example (illustrative).** A linux-arm64 file is separate from a windows-x64 file.

**Limits.** Use the actual release, tag, target revision and asset metadata. Drafts, prereleases, latest designation and downloadable artifacts are separate facts; do not publish during validation. The example is illustrative, not an executed result.

**Result to check.** Verify every named artifact against its build metadata.

**Evidence.** [Primary research lead](https://docs.github.com/en/repositories/releasing-projects-on-github/managing-releases-in-a-repository). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
