<!-- catalog
{
  "title": "Document nonstandard calendar interpretation",
  "summary": "Name calendar and compatible decoding route.",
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
  "use_when": "Scientific time axes use alternative calendars."
}
-->

# Document nonstandard calendar interpretation

**Use when.** Scientific time axes use alternative calendars.

**Problem.** Readers assume all timestamps follow Gregorian dates.

**Practice.** Name calendar and compatible decoding route.

**Example (illustrative).** A model uses a 360-day calendar.

**Limits.** Match the dataset revision, backend, group, encoding, calendar and chunking assumptions. Decoded values and on-disk representation can differ; do not overwrite a scientific source fixture to prove decoding. The example is illustrative, not an executed result.

**Result to check.** Inspect decoded dates using the specified calendar.

**Evidence.** [Primary research lead](https://docs.xarray.dev/en/stable/user-guide/io.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
