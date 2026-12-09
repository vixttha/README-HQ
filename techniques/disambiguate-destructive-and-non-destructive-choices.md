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

**Problem.** A UI presents similarly named actions with different side effects. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Name the exact control and describe its concrete consequence before the reader selects it.

**Example (illustrative).** Remove from list detaches an entry; Delete data removes the stored object.

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** A disposable fixture demonstrates the difference without risking real state.

**Evidence.** [Primary research lead](https://developers.google.com/style/procedures). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.
