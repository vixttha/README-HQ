<!-- catalog
{
  "title": "Publish dataset group selection path",
  "summary": "Name the group path used by each example.",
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
  "use_when": "A hierarchical scientific file contains multiple groups."
}
-->

# Publish dataset group selection path

**Use when.** A hierarchical scientific file contains multiple groups.

**Problem.** Readers load the root and miss intended variables.

**Practice.** Name the group path used by each example.

**Example (illustrative).** Observations are stored in a nested group.

**Limits.** Match the dataset revision, backend, group, encoding, calendar and chunking assumptions. Decoded values and on-disk representation can differ; do not overwrite a scientific source fixture to prove decoding. The example is illustrative, not an executed result.

**Result to check.** Open the stated group and list variables.

**Evidence.** [Primary research lead](https://docs.xarray.dev/en/stable/user-guide/io.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
