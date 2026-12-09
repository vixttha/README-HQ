<!-- catalog
{
  "title": "Disambiguate destructive and non-destructive choices",
  "summary": "Name the exact control and describe its concrete consequence before the reader selects it.",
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
  "use_when": "A UI presents similarly named actions with different side effects."
}
-->

# Disambiguate destructive and non-destructive choices

**Use when.** A UI presents similarly named actions with different side effects.

**Problem.** Two similarly labeled controls may remove different amounts of state, so an ambiguous instruction risks data loss.

**Practice.** Name the exact control and describe its concrete consequence before the reader selects it.

**Example (illustrative).** Remove from list detaches an entry; Delete data removes the stored object.

**Limits.** Use reversible inspection or disposable fixtures, not actual user data. Do not promise recovery or undo that is not supported. The example is illustrative, not an executed result.

**Result to check.** Inspect the actual confirmation dialogs for two disposable synthetic objects. Compare the wording with the README's stated consequences and verify the non-destructive route preserves the intended sentinel.

**Evidence.** [Google developer documentation style guide](https://developers.google.com/style/ui-elements). Instructions identify controls by their actual labels and relevant context; consequence disclosure is an additional safety adaptation. Live guidance inspected; target execution and README adoption remain unverified.
