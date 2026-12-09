<!-- catalog
{
  "title": "Document algorithm selection performance tradeoff",
  "summary": "Explain the actual selection configuration and separate measured speed from reproducibility behavior.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "ml-reproducibility",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A framework chooses algorithms using runtime or benchmark settings."
}
-->

# Document algorithm selection performance tradeoff

**Use when.** A framework chooses algorithms using runtime or benchmark settings.

**Problem.** A deterministic or alternate algorithm can have different runtime or memory costs that change the meaning of performance results.

**Practice.** Explain the actual selection configuration and separate measured speed from reproducibility behavior.

**Example (illustrative).** A reproducibility configuration uses a different selection policy than a performance-oriented run.

**Limits.** Record the actual software, device, precision, seed and algorithm settings relevant to the claim. Do not equate one deterministic configuration with universal bitwise reproducibility. The illustrative example is not an executed result.

**Result to check.** Compare documented settings and separately measured outcomes.

**Evidence.** [Primary research lead](https://docs.pytorch.org/docs/stable/notes/randomness.html). Proposed documentation adaptation, not an independently executed target check.
