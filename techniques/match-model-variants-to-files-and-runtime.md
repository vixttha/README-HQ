<!-- catalog
{
  "title": "Match model variants to their files and runtime",
  "summary": "List model variant, exact file, precision, base lineage and compatible runtime in one table.",
  "tasks": [
    "overview"
  ],
  "tags": [
    "ai-ml"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A model family ships multiple weights or runtimes."
}
-->

# Match model variants to their files and runtime

**Use when.** A model family ships multiple weights or runtimes.

**Problem.** A model family ships multiple weights or runtimes. Missing documentation makes the reader's interpretation or next action ambiguous.

**Practice.** List model variant, exact file, precision, base lineage and compatible runtime in one table.

**Example (illustrative).** Illustrative: model-small Q4 uses a GGUF runtime; model-small FP16 uses a compatible tensor runtime.

**Limits.** Apply only where the stated condition holds. Do not claim evidence for untested environments, inaccessible inputs or unsupported variants.

**Result to check.** A reader selects a file and runtime for the same variant without guessing.

**Evidence.** Research leads, not a verified reader outcome: [Gemma variant and memory guide](https://gemma.ai/models/gemma-4/) · [Gemma GGUF model card](https://huggingface.co/google/gemma-3-12b-pt-qat-q4_0-gguf)
