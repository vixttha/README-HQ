<!-- catalog
{
  "title": "Document allowed-failure matrix entries",
  "summary": "Name nonblocking combinations and distinguish their individual result from the overall workflow conclusion.",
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
  "use_when": "A matrix intentionally permits selected experimental jobs to fail."
}
-->

# Document allowed-failure matrix entries

**Use when.** A matrix intentionally permits selected experimental jobs to fail.

**Problem.** A matrix intentionally permits selected experimental jobs to fail. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Name nonblocking combinations and distinguish their individual result from the overall workflow conclusion.

**Example (illustrative).** An experimental platform may fail while mandatory platforms pass.

**Limits.** Do not count allowed failures as passed configurations. Distinguish job-level and step-level continue-on-error. The example is illustrative, not an executed result.

**Result to check.** Compare the matrix configuration and each experimental job's actual step result with the aggregate conclusion. Use a harmless deliberately failing fixture to demonstrate the declared behavior.

**Evidence.** [GitHub Actions workflow syntax](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idcontinue-on-error). An explicitly nonblocking job can fail without failing the workflow. Live reference; target execution and README adoption remain unverified.
