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

**Problem.** A command can initialize pinned content or intentionally change dependency selection. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Separate restoring the recorded commit from selecting a newer upstream commit.

**Example (illustrative).** A reproducible build uses the recorded gitlink, not the latest upstream branch.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect parent and child revisions to verify the documented selection.

**Evidence.** [Primary research lead](https://git-scm.com/docs/gitsubmodules). Proposed documentation adaptation, not an independently executed target check.
