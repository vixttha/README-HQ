<!-- catalog
{
  "title": "Document random seed coverage",
  "summary": "Name which generators are initialized and distinguish those from uncontrolled sources of randomness.",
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
  "use_when": "A numerical example uses several random number generators."
}
-->

# Document random seed coverage

**Use when.** A numerical example uses several random number generators.

**Problem.** Setting one random seed may leave other random number generators or libraries uncontrolled.

**Practice.** Name which generators are initialized and distinguish those from uncontrolled sources of randomness.

**Example (illustrative).** A fixture records its framework and preprocessing seeds separately.

**Limits.** Record the actual software, device, precision, seed and algorithm settings relevant to the claim. Do not equate one deterministic configuration with universal bitwise reproducibility. The illustrative example is not an executed result.

**Result to check.** Inspect the recorded generator configuration and rerun the fixture.

**Evidence.** [Primary research lead](https://docs.pytorch.org/docs/stable/notes/randomness.html). Proposed documentation adaptation, not an independently executed target check.
