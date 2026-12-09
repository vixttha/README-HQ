<!-- catalog
{
  "title": "Document feature test matrix boundaries",
  "summary": "Name configurations actually tested and separate unsupported or untested combinations.",
  "tasks": [
    "handoff",
    "verification"
  ],
  "tags": [
    "rust-packaging",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A crate tests selected feature configurations rather than every subset."
}
-->

# Document feature test matrix boundaries

**Use when.** A crate tests selected feature configurations rather than every subset.

**Problem.** A crate tests selected feature configurations rather than every subset. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Name configurations actually tested and separate unsupported or untested combinations.

**Example (illustrative).** CI covers default, minimal and a supported full configuration.

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** Compare recorded matrix jobs with the documented feature evidence.

**Evidence.** [Primary research lead](https://doc.rust-lang.org/cargo/reference/features.html). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.
