<!-- catalog
{
  "title": "Publish automated regression search exit contract",
  "summary": "State how the script distinguishes pass, fail and skip.",
  "tasks": [
    "handoff",
    "verification"
  ],
  "tags": [
    "git-bisect",
    "research-expansion",
    "expansion-v0110",
    "git",
    "github"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A search tool executes a test script."
}
-->

# Publish automated regression search exit contract

**Use when.** A search tool executes a test script.

**Problem.** Unrelated command failures may be classified as product failures.

**Practice.** State how the script distinguishes pass, fail and skip.

**Example (illustrative).** A test script uses the documented bisect exit values.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Exercise each exit case with fixtures.

**Evidence.** [Primary research lead](https://git-scm.com/docs/git-bisect). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
