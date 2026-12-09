<!-- catalog
{
  "title": "Document worker randomness initialization",
  "summary": "State how worker randomness is initialized and distinguish it from the main process seed.",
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
  "use_when": "A data loader uses multiple workers."
}
-->

# Document worker randomness initialization

**Use when.** A data loader uses multiple workers.

**Problem.** Worker processes can introduce additional randomness even when the main process uses a fixed seed.

**Practice.** State how worker randomness is initialized and distinguish it from the main process seed.

**Example (illustrative).** A fixture gives each data-loading worker its configured seed route.

**Limits.** Record the actual software, device, precision, seed and algorithm settings relevant to the claim. Do not equate one deterministic configuration with universal bitwise reproducibility. The illustrative example is not an executed result.

**Result to check.** Inspect worker-specific synthetic random outputs across repeated runs.

**Evidence.** [Primary research lead](https://docs.pytorch.org/docs/stable/notes/randomness.html). Proposed documentation adaptation, not an independently executed target check.
