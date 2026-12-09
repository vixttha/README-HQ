<!-- catalog
{
  "title": "Distinguish source archive from maintainer uploaded binary",
  "summary": "Label each download by artifact kind.",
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
  "use_when": "A release includes generated source bundles and explicit assets."
}
-->

# Distinguish source archive from maintainer uploaded binary

**Use when.** A release includes generated source bundles and explicit assets.

**Problem.** Consumers download source when expecting an executable.

**Practice.** Label each download by artifact kind.

**Example (illustrative).** A zip of sources is separate from a platform executable.

**Limits.** Use the actual release, tag, target revision and asset metadata. Drafts, prereleases, latest designation and downloadable artifacts are separate facts; do not publish during validation. The example is illustrative, not an executed result.

**Result to check.** Inspect asset names and file contents.

**Evidence.** [Primary research lead](https://docs.github.com/en/repositories/releasing-projects-on-github/managing-releases-in-a-repository). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
