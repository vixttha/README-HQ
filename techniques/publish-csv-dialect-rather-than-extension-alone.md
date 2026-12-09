<!-- catalog
{
  "title": "Publish CSV dialect rather than extension alone",
  "summary": "Specify delimiter, quote convention and relevant escaping.",
  "tasks": [
    "handoff",
    "quickstart"
  ],
  "tags": [
    "csv-contract",
    "research-expansion",
    "expansion-v0110"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A dataset exchanges delimited text."
}
-->

# Publish CSV dialect rather than extension alone

**Use when.** A dataset exchanges delimited text.

**Problem.** Readers assume the same separator and quoting rules everywhere.

**Practice.** Specify delimiter, quote convention and relevant escaping.

**Example (illustrative).** A semicolon-delimited export quotes embedded separators.

**Limits.** Match the real parser, encoding, delimiter, quoting and missing-value convention. Test a fixture with embedded delimiters/newlines and avoid assuming a universal typed null representation. The example is illustrative, not an executed result.

**Result to check.** Parse a fixture containing the delimiter.

**Evidence.** [Primary research lead](https://docs.python.org/3/library/csv.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
