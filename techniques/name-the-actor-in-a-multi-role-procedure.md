<!-- catalog
{
  "title": "Name the actor in a multi-role procedure",
  "summary": "Label the actor at the transition and state the needed access, rather than writing every step as if one role performs it.",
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
  "use_when": "A task switches from developer to administrator or operator."
}
-->

# Name the actor in a multi-role procedure

**Use when.** A task switches from developer to administrator or operator.

**Problem.** A reader may attempt a privileged action from the wrong account or miss an administrator-to-user handoff.

**Practice.** Label the actor at the transition and state the needed access, rather than writing every step as if one role performs it.

**Example (illustrative).** An administrator enables access; the developer then runs the sample request.

**Limits.** Do not share credentials or increase privileges to make a procedure pass. Identify real permissions rather than inventing role names. The example is illustrative, not an executed result.

**Result to check.** Use a synthetic administrator and ordinary user fixture. Walk through the documented actor transitions and verify each permitted action and the handoff state; record denied actions separately.

**Evidence.** [Google developer documentation style guide](https://developers.google.com/style/highlights). Active voice and explicit actors clarify who performs an action; role handoff is a project-specific application. Live guidance inspected; target execution and README adoption remain unverified.
