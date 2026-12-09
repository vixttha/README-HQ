<!-- catalog
{
  "title": "Identify the argument separator",
  "summary": "Show the actual end-of-options or forwarding delimiter when supported and explain which parser consumes each argument.",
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
  "use_when": "A command forwards arguments to another program or accepts names resembling options."
}
-->

# Identify the argument separator

**Use when.** A command forwards arguments to another program or accepts names resembling options.

**Problem.** A command forwards arguments to another program or accepts names resembling options. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Show the actual end-of-options or forwarding delimiter when supported and explain which parser consumes each argument.

**Example (illustrative).** Pass a filename beginning with a hyphen after the supported separator.

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** A fixture with an option-like filename is handled as data.

**Evidence.** [Primary research lead](https://developers.google.com/style/code-syntax). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.
