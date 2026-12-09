<!-- catalog
{
  "title": "Name the actual execution shell in CI",
  "summary": "Document the actual shell used by a command and distinguish its syntax from the runner operating system.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "workflow-ci",
    "research-expansion",
    "github-actions",
    "ci-cd",
    "continuous-integration",
    "git",
    "github"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A workflow uses runner-specific or explicit shells."
}
-->

# Name the actual execution shell in CI

**Use when.** A workflow uses runner-specific or explicit shells.

**Problem.** A workflow uses runner-specific or explicit shells. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Document the actual shell used by a command and distinguish its syntax from the runner operating system.

**Example (illustrative).** A Windows runner executes a PowerShell command rather than a POSIX shell command.

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** Inspect workflow shell configuration and run logs for the relevant job.

**Evidence.** [Primary research lead](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.
