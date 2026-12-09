<!-- catalog
{
  "title": "Document input encoding selection",
  "summary": "Identify supported automatic detection and explicit encoding overrides; use an example with known encoding.",
  "tasks": [
    "first-result"
  ],
  "tags": [
    "cli-search",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A tool reads text that may use different encodings."
}
-->

# Document input encoding selection

**Use when.** A tool reads text that may use different encodings.

**Problem.** A tool reads text that may use different encodings. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Identify supported automatic detection and explicit encoding overrides; use an example with known encoding.

**Example (illustrative).** A UTF-16 fixture is read using the documented encoding option when necessary.

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** Search a known encoded fixture and confirm the expected match.

**Evidence.** [Primary research lead](https://github.com/BurntSushi/ripgrep/blob/master/GUIDE.md). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.
