<!-- catalog
{
  "title": "Document time-zone selection in reader examples",
  "summary": "State the actual selected zone and distinguish it from the stored instant or server configuration.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "internationalization",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A displayed timestamp depends on a time-zone setting."
}
-->

# Document time-zone selection in reader examples

**Use when.** A displayed timestamp depends on a time-zone setting.

**Problem.** A reader may interpret the same instant as a different local date when the selected zone is implicit.

**Practice.** State the actual selected zone and distinguish it from the stored instant or server configuration.

**Example (illustrative).** A fixture event is shown in the user's selected zone without changing its stored time.

**Limits.** A fixed offset is not a full time-zone rule set. Do not assume server locale, browser locale and selected zone are identical. The example is illustrative, not an executed result.

**Result to check.** Display one synthetic instant using two explicit supported zones, including an applicable daylight-saving transition case. Verify the underlying instant remains unchanged and document the effective zone and offset.

**Evidence.** [Internationalization reference](https://www.w3.org/TR/international-specs/). Locale-affected time values require an explicit interpretation; time zone and stored instant are separate concepts. Live reference inspected; target execution and README adoption remain unverified.
