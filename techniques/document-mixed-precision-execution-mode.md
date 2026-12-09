<!-- catalog
{
  "title": "Document mixed precision execution mode",
  "summary": "State the actual precision policy and distinguish it from artifact weight precision and output tolerances.",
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
  "use_when": "A model run uses varying numeric precision."
}
-->

# Document mixed precision execution mode

**Use when.** A model run uses varying numeric precision.

**Problem.** Mixed-precision configuration affects numerical behavior, so results from different precision modes may not be comparable.

**Practice.** State the actual precision policy and distinguish it from artifact weight precision and output tolerances.

**Example (illustrative).** A fixture uses its documented mixed precision mode while weights have a separate storage format.

**Limits.** Record the actual software, device, precision, seed and algorithm settings relevant to the claim. Do not equate one deterministic configuration with universal bitwise reproducibility. The illustrative example is not an executed result.

**Result to check.** Inspect the execution configuration and resulting measured outputs.

**Evidence.** [Primary research lead](https://docs.pytorch.org/docs/stable/notes/randomness.html). Proposed documentation adaptation, not an independently executed target check.
