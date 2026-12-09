<!-- catalog
{
  "title": "Prerequisites next to the task",
  "summary": "Name tools, versions, access, and prior setup before any commands depend on them.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "onboarding",
    "prerequisites"
  ],
  "aliases": [
    "task prerequisites"
  ],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A command assumes an installed tool, a credential, or a running service."
}
-->

# Prerequisites next to the task

**Use when.** A command assumes an installed tool, a credential, or a running service.

**Reader task.** Quickstart and adoption.

**Problem.** A command can fail because a required tool, credential or service was not identified before the command.

**Practice.** Name tools, versions, access, and prior setup before any commands depend on them.

**Example (illustrative).** Put the database version and sample credentials setup directly above the import command.

**Limits.** Name the minimum requirements for this task and distinguish optional tools. Never include actual credentials or suggest broad permissions by default.

**Result to check.** A clean environment can follow the task without discovering a missing dependency mid-run.

**Evidence.** Illustrative practice. Add a project example or test result when this technique is evaluated.
