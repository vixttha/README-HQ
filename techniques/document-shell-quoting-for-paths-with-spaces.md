<!-- catalog
{
  "title": "Document shell quoting for paths with spaces",
  "summary": "Show a realistic quoted path in the documented shell and explain which part the reader replaces.",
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
  "use_when": "Commands accept user-controlled paths."
}
-->

# Document shell quoting for paths with spaces

**Use when.** Commands accept user-controlled paths.

**Problem.** Commands accept user-controlled paths. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Show a realistic quoted path in the documented shell and explain which part the reader replaces.

**Example (illustrative).** Use a quoted path to a folder named Demo Files in the example.

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** Run the exact sample against a disposable directory containing spaces.

**Evidence.** [Primary research lead](https://developers.google.com/style/code-syntax). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.
