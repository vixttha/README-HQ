<!-- catalog
{
  "title": "Document CSV newline handling at file open",
  "summary": "State the appropriate newline opening mode for the supported parser.",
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
  "use_when": "A CSV parser owns record newline processing."
}
-->

# Document CSV newline handling at file open

**Use when.** A CSV parser owns record newline processing.

**Problem.** Embedded newlines are corrupted by conflicting text handling.

**Practice.** State the appropriate newline opening mode for the supported parser.

**Example (illustrative).** A quoted description contains a line break.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Round-trip the fixture without changing its value.

**Evidence.** [Primary research lead](https://docs.python.org/3/library/csv.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
