<!-- catalog
{
  "title": "Provide a way to verify saved results without rerunning everything",
  "summary": "Link saved outputs, checksums, producing commands and the smaller checks possible from those outputs.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "research"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "Full reproduction is costly or requires unavailable compute."
}
-->

# Provide a way to verify saved results without rerunning everything

**Use when.** Full reproduction is costly or requires unavailable compute.

**Problem.** Full reproduction is costly or requires unavailable compute. Missing documentation makes the reader's interpretation or next action ambiguous.

**Practice.** Link saved outputs, checksums, producing commands and the smaller checks possible from those outputs.

**Example (illustrative).** Illustrative: verify archived predictions and recompute a metric without retraining.

**Limits.** Apply only where the stated condition holds. Do not claim evidence for untested environments, inaccessible inputs or unsupported variants.

**Result to check.** The reader can distinguish output verification from full reproduction.

**Evidence.** Research leads, not a verified reader outcome: [World Bank guidance for computationally intensive packages](https://github.com/worldbank/wb-reproducible-research-repository/blob/main/guidance_note_wb.md#computationally-intensive-packages)
