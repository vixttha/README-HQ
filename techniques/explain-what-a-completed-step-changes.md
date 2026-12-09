<!-- catalog
{
  "title": "Explain what a completed step changes",
  "summary": "Identify the actual state transition or created object next to the relevant step.",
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
  "use_when": "The effect of a procedure is not immediately visible."
}
-->

# Explain what a completed step changes

**Use when.** The effect of a procedure is not immediately visible.

**Problem.** A reader can execute a command without recognizing whether the intended object or state transition occurred.

**Practice.** Identify the actual state transition or created object next to the relevant step.

**Example (illustrative).** Saving a configuration creates a new profile; applying it changes the active profile.

**Limits.** Avoid narrating obvious effects for every step; prioritize consequential or ambiguous changes. Do not infer unrelated side effects. The example is illustrative, not an executed result.

**Result to check.** Capture the initial state of a disposable fixture, perform the exact documented action, then inspect the named changed object and unaffected sentinel. Compare with the expected result.

**Evidence.** [Google developer documentation style guide](https://developers.google.com/style/procedures#steps-with-results-or-justifications). An action can be followed by its observable result when that helps navigation. Live guidance inspected; target execution and README adoption remain unverified.
