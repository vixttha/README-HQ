<!-- catalog
{
  "title": "Explain CSV missing versus empty value representation",
  "summary": "Document the project's explicit null and empty-string policy.",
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
  "use_when": "A text export has no universal typed null convention."
}
-->

# Explain CSV missing versus empty value representation

**Use when.** A text export has no universal typed null convention.

**Problem.** An empty field may represent several meanings.

**Practice.** Document the project's explicit null and empty-string policy.

**Example (illustrative).** A named sentinel represents missing data.

**Limits.** Match the real parser, encoding, delimiter, quoting and missing-value convention. Test a fixture with embedded delimiters/newlines and avoid assuming a universal typed null representation. The example is illustrative, not an executed result.

**Result to check.** Round-trip missing and empty fixture values.

**Evidence.** [Primary research lead](https://docs.python.org/3/library/csv.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
