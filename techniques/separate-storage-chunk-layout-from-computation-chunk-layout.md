<!-- catalog
{
  "title": "Separate storage chunk layout from computation chunk layout",
  "summary": "Document on-disk chunks and in-memory task chunks separately.",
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
  "use_when": "Array storage and processing have different chunk choices."
}
-->

# Separate storage chunk layout from computation chunk layout

**Use when.** Array storage and processing have different chunk choices.

**Problem.** Readers assume rechunking necessarily changes source files.

**Practice.** Document on-disk chunks and in-memory task chunks separately.

**Example (illustrative).** Read with alternate Dask chunking without rewriting the file.

**Limits.** Match the dataset revision, backend, group, encoding, calendar and chunking assumptions. Decoded values and on-disk representation can differ; do not overwrite a scientific source fixture to prove decoding. The example is illustrative, not an executed result.

**Result to check.** Inspect stored metadata and array chunks.

**Evidence.** [Primary research lead](https://docs.xarray.dev/en/stable/user-guide/io.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
