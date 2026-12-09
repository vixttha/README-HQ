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

**Problem.** An operating-system label alone does not determine the shell interpreting a CI step, so a reader may copy incompatible syntax or misread error handling.

**Practice.** Document the actual shell used by a command and distinguish its syntax from the runner operating system.

**Example (illustrative).** A Windows runner executes a PowerShell command rather than a POSIX shell command.

**Limits.** Do not infer shell syntax from the operating system alone. Shell-specific error propagation can differ. The example is illustrative, not an executed result.

**Result to check.** Inspect workflow and job defaults plus the step override; read the public runner log for the effective shell. Run a harmless fixture command using the documented syntax on each supported configuration.

**Evidence.** [GitHub Actions workflow syntax](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idstepsshell). Explicit shell configuration and platform defaults affect how a run script is interpreted. Live reference; target execution and README adoption remain unverified.

**Related technique.** [separate platform commands](separate-platform-commands.md). This record establishes the effective automation shell from workflow configuration and logs; the general quickstart record separates commands readers enter on their platforms.
