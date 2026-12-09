<!-- catalog
{
  "title": "Document release tag target identity",
  "summary": "Record the tag and resolved source commit.",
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
  "use_when": "A release is associated with a Git tag."
}
-->

# Document release tag target identity

**Use when.** A release is associated with a Git tag.

**Problem.** Readers assume the release points to the latest default branch.

**Practice.** Record the tag and resolved source commit.

**Example (illustrative).** A maintenance release references its own commit.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Resolve the published tag and compare it with build evidence.

**Evidence.** [Primary research lead](https://docs.github.com/en/repositories/releasing-projects-on-github/managing-releases-in-a-repository). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
