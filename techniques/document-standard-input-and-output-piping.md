<!-- catalog
{
  "title": "Document standard input and output piping",
  "summary": "Identify which stream carries machine-readable data, and show the supported producer-to-consumer pipeline.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "code-presentation",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A tool consumes or emits streamed data."
}
-->

# Document standard input and output piping

**Use when.** A tool consumes or emits streamed data.

**Problem.** A tool consumes or emits streamed data. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Identify which stream carries machine-readable data, and show the supported producer-to-consumer pipeline.

**Example (illustrative).** A JSON-producing command feeds a compatible formatter through standard output.

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** A fixture pipeline yields parseable data without mixing progress messages.

**Evidence.** [Primary research lead](https://developers.google.com/style/code-syntax). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.
