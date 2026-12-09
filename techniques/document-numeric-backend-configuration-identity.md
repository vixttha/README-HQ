<!-- catalog
{
  "title": "Document numeric backend configuration identity",
  "summary": "Record the relevant backend configuration as part of the reproduction environment and avoid assuming defaults are identical across versions.",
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
  "use_when": "A result depends on selected numerical backend settings."
}
-->

# Document numeric backend configuration identity

**Use when.** A result depends on selected numerical backend settings.

**Problem.** Different numerical backend settings can change computed results or performance even with identical high-level code.

**Practice.** Record the relevant backend configuration as part of the reproduction environment and avoid assuming defaults are identical across versions.

**Example (illustrative).** A fixture reports its selected backend settings alongside its run identity.

**Limits.** Record the actual software, device, precision, seed and algorithm settings relevant to the claim. Do not equate one deterministic configuration with universal bitwise reproducibility. The illustrative example is not an executed result.

**Result to check.** Inspect the effective configuration for the exact reproduced run.

**Evidence.** [Primary research lead](https://docs.pytorch.org/docs/stable/notes/randomness.html). Proposed documentation adaptation, not an independently executed target check.
