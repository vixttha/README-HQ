<!-- catalog
{
  "title": "Distinguish CSV header names from field order",
  "summary": "State whether consumers use column names or positions.",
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
  "use_when": "A tabular file supports positional or named parsing."
}
-->

# Distinguish CSV header names from field order

**Use when.** A tabular file supports positional or named parsing.

**Problem.** Readers silently misassign values after columns are reordered.

**Practice.** State whether consumers use column names or positions.

**Example (illustrative).** The sample reader maps columns by header.

**Limits.** Match the real parser, encoding, delimiter, quoting and missing-value convention. Test a fixture with embedded delimiters/newlines and avoid assuming a universal typed null representation. The example is illustrative, not an executed result.

**Result to check.** Reorder a fixture and inspect parsed fields.

**Evidence.** [Primary research lead](https://docs.python.org/3/library/csv.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
