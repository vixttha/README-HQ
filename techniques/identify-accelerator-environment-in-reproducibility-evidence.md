<!-- catalog
{
  "title": "Identify accelerator environment in reproducibility evidence",
  "summary": "Record the actual device and relevant software environment rather than treating a CPU result as GPU proof.",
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
  "use_when": "A numerical run executes on particular acceleration hardware and libraries."
}
-->

# Identify accelerator environment in reproducibility evidence

**Use when.** A numerical run executes on particular acceleration hardware and libraries.

**Problem.** Results measured on a different accelerator, driver or numerical environment may not reproduce the documented benchmark.

**Practice.** Record the actual device and relevant software environment rather than treating a CPU result as GPU proof.

**Example (illustrative).** A result identifies CPU or the specific tested accelerator and framework version.

**Limits.** Record the actual software, device, precision, seed and algorithm settings relevant to the claim. Do not equate one deterministic configuration with universal bitwise reproducibility. The illustrative example is not an executed result.

**Result to check.** Read the actual run metadata and compare it with the evidence statement.

**Evidence.** [Primary research lead](https://docs.pytorch.org/docs/stable/notes/randomness.html). Proposed documentation adaptation, not an independently executed target check.
