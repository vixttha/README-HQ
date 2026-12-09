<!-- catalog
{
  "title": "Expose the procedure starting state",
  "summary": "State the required active screen, selected object or mode before step one, not only installed prerequisites.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "writing",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "An action depends on a particular UI state or prior session."
}
-->

# Expose the procedure starting state

**Use when.** An action depends on a particular UI state or prior session.

**Problem.** The right control can be unavailable when a reader begins in a different screen, mode or selected object.

**Practice.** State the required active screen, selected object or mode before step one, not only installed prerequisites.

**Example (illustrative).** Open the existing workspace in edit mode before selecting its settings.

**Limits.** Separate installed prerequisites from current interface state. Do not assume every account has the same role, default selection or layout. The example is illustrative, not an executed result.

**Result to check.** Start from the documented supported entry point in a synthetic fixture, follow the stated route to the required mode and verify the first action is available. Test a representative alternate starting state separately.

**Evidence.** [Google developer documentation style guide](https://developers.google.com/style/procedures). The procedure identifies the environment or interface context before actions depend on it. Live guidance inspected; target execution and README adoption remain unverified.

**Related technique.** [prerequisites next to the task](prerequisites-next-to-the-task.md). Installed tools, access and dependencies belong in task prerequisites. This record describes the selected object, screen or session state immediately before an action.
