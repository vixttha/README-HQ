<!-- catalog
{
  "title": "Distinguish encoded scientific values from decoded values",
  "summary": "Describe scale and offset metadata and decoded units.",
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
  "use_when": "A dataset stores packed numeric values."
}
-->

# Distinguish encoded scientific values from decoded values

**Use when.** A dataset stores packed numeric values.

**Problem.** Readers compare raw integers with scaled measurements.

**Practice.** Describe scale and offset metadata and decoded units.

**Example (illustrative).** Stored integers decode into fractional observations.

**Limits.** Match the dataset revision, backend, group, encoding, calendar and chunking assumptions. Decoded values and on-disk representation can differ; do not overwrite a scientific source fixture to prove decoding. The example is illustrative, not an executed result.

**Result to check.** Read the same variable with and without decoding.

**Evidence.** [Primary research lead](https://docs.xarray.dev/en/stable/user-guide/io.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
