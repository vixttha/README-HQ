<!-- catalog
{
  "title": "Recovery beside the failed step",
  "summary": "Put a common failure and its recovery close to the command or action that produces it.",
  "tasks": [
    "first-result"
  ],
  "tags": [
    "troubleshooting"
  ],
  "aliases": [
    "inline troubleshooting"
  ],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A common failure occurs at a specific command or prerequisite."
}
-->

# Recovery beside the failed step

**Use when.** A common failure occurs at a specific command or prerequisite.

**Reader task.** First result and recovery.

**Problem.** A reader encountering a predictable failure may abandon the task or search through unrelated troubleshooting.

**Practice.** Put a common failure and its recovery close to the command or action that produces it.

**Example (illustrative).** Under the connect command, explain what a connection refusal means and link the startup check.

**Limits.** Use symptom-specific, low-risk checks and documented remedies. Escalate when causes are uncertain; do not silently alter persistent state.

**Result to check.** An intentionally skipped prerequisite produces the stated symptom and the recovery works.

**Evidence.** Illustrative practice. Add a project example or test result when this technique is evaluated.

**Related technique.** [task local help link](task-local-help-link.md). This record supplies a symptom-specific diagnostic and recovery action beside the failed command; the linked navigation technique supplies a nearby route to maintained help, even without an observed failure.
