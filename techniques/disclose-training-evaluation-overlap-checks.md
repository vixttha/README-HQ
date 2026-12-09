<!-- catalog
{
  "title": "Disclose checks for training and evaluation overlap",
  "summary": "Describe sources checked, overlap method, match disposition and inaccessible sources.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "ai-ml"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "Model evaluation may overlap with training or tuning data."
}
-->

# Disclose checks for training and evaluation overlap

**Use when.** Model evaluation may overlap with training or tuning data.

**Problem.** Model evaluation may overlap with training or tuning data. Missing documentation makes the reader's interpretation or next action ambiguous.

**Practice.** Describe sources checked, overlap method, match disposition and inaccessible sources.

**Example (illustrative).** Illustrative: exact-text matching against the available training manifest; other sources not checked.

**Limits.** Apply only where the stated condition holds. Do not claim evidence for untested environments, inaccessible inputs or unsupported variants.

**Result to check.** The reader can identify which overlap claims are supported.

**Evidence.** Research leads, not a verified reader outcome: [Phi-4-mini-instruct model card](https://huggingface.co/microsoft/Phi-4-mini-instruct/blob/main/README.md)
