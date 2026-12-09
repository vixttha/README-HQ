<!-- catalog
{
  "title": "Clarify whether a step is repeated per item",
  "summary": "State the unit of repetition and where the procedure resumes after processing each item.",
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
  "use_when": "A task applies to multiple files, modules or accounts."
}
-->

# Clarify whether a step is repeated per item

**Use when.** A task applies to multiple files, modules or accounts.

**Problem.** A reader may perform an operation only once when each selected object requires a separate operation.

**Practice.** State the unit of repetition and where the procedure resumes after processing each item.

**Example (illustrative).** Repeat the import step for each selected manifest, then generate one report.

**Limits.** Do not repeat a non-idempotent operation unless the actual product supports the stated behavior. Distinguish one-time setup and per-item work. The example is illustrative, not an executed result.

**Result to check.** Give a synthetic two-item fixture and run the written procedure once for each item. Verify both items have the intended state and the shared completion step occurs once.

**Evidence.** [Google developer documentation style guide](https://developers.google.com/style/procedures). Ordered procedures need explicit sequence and context; the repetition boundary is a project-specific adaptation. Live guidance inspected; target execution and README adoption remain unverified.
