<!-- catalog
{
  "title": "Explain scientific missing value encoding",
  "summary": "State fill-value convention and decoded representation.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "xarray-io",
    "research-expansion",
    "expansion-v018",
    "data",
    "research"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A file encodes missing measurements with sentinels."
}
-->

# Explain scientific missing value encoding

**Use when.** A file encodes missing measurements with sentinels.

**Problem.** Readers mistake sentinel values for observations.

**Practice.** State fill-value convention and decoded representation.

**Example (illustrative).** A designated integer fill value becomes missing data.

**Limits.** Match the dataset revision, backend, group, encoding, calendar and chunking assumptions. Decoded values and on-disk representation can differ; do not overwrite a scientific source fixture to prove decoding. The example is illustrative, not an executed result.

**Result to check.** Decode a fixture containing the sentinel.

**Evidence.** [Primary research lead](https://docs.xarray.dev/en/stable/user-guide/io.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
