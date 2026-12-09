<!-- catalog
{
  "title": "Explain mutually exclusive command options",
  "summary": "Group exclusive flags in the syntax explanation and give one valid concrete choice for each relevant mode.",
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
  "use_when": "A CLI exposes alternatives that cannot be used together."
}
-->

# Explain mutually exclusive command options

**Use when.** A CLI exposes alternatives that cannot be used together.

**Problem.** A CLI exposes alternatives that cannot be used together. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Group exclusive flags in the syntax explanation and give one valid concrete choice for each relevant mode.

**Example (illustrative).** Select either JSON output or the interactive view, not both.

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** A reader selects a supported combination and recognizes the conflict error.

**Evidence.** [Primary research lead](https://developers.google.com/style/code-syntax). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.

**Source review (2026-12-08).** [Inspected reference](https://docs.python.org/3.12/library/argparse.html#mutual-exclusion). Python 3.12 argparse mutual-exclusion guidance supports the parser behavior; version-scoped, not an immutable source. No target execution is asserted.
