<!-- catalog
{
  "title": "Starting directory and checkout",
  "summary": "State where commands begin and which revision or project root they expect.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "onboarding"
  ],
  "aliases": [
    "working directory setup"
  ],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A step depends on the checkout, subdirectory, or package root."
}
-->

# Starting directory and checkout

**Use when.** A step depends on the checkout, subdirectory, or package root.

**Reader task.** Quickstart and adoption.

**Problem.** A correct command may fail or affect the wrong files when it runs from an unexpected directory or revision.

**Practice.** State where commands begin and which revision or project root they expect.

**Example (illustrative).** Clone the repository, enter its demo directory, and run the command from there.

**Limits.** Name the intended root and ref, and verify them before state-changing commands. Avoid assuming every checkout has an identical layout.

**Result to check.** A reader following the steps from an empty directory reaches the right checkout and working path.

**Evidence.** Illustrative practice. Add a project example or test result when this technique is evaluated.
