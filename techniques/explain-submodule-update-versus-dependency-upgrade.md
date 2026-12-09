<!-- catalog
{
  "title": "Explain submodule update versus dependency upgrade",
  "summary": "Separate restoring the recorded commit from selecting a newer upstream commit.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "git-dependencies",
    "research-expansion",
    "git",
    "github"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A command can initialize pinned content or intentionally change dependency selection."
}
-->

# Explain submodule update versus dependency upgrade

**Use when.** A command can initialize pinned content or intentionally change dependency selection.

**Problem.** Updating a checkout to its recorded dependency revision differs from intentionally advancing the parent's dependency pin.

**Practice.** Separate restoring the recorded commit from selecting a newer upstream commit.

**Example (illustrative).** A reproducible build uses the recorded gitlink, not the latest upstream branch.

**Limits.** Inspect exact parent and dependency refs and authorized object access. Test initialization or fetch in an isolated checkout; do not advance a dependency pin when the reader only intends to materialize it. The illustrative example is not an executed result.

**Result to check.** Inspect the parent gitlink and child HEAD after ordinary pinned checkout. For a separately authorized upgrade, record the new child revision and review the parent gitlink diff; do not combine the two workflows.

**Evidence.** [Git manual, live reference](https://git-scm.com/docs/git-submodule) — Options: --remote and --checkout. Remote updating selects a remote-tracking target instead of the parent's recorded commit. Mechanism inspected; README adoption and target execution remain unverified.
