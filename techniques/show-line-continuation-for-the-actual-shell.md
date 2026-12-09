<!-- catalog
{
  "title": "Show line continuation for the actual shell",
  "summary": "Use the supported shell's continuation syntax or provide a single-line alternative; separate it from output.",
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
  "use_when": "A long command spans several display lines."
}
-->

# Show line continuation for the actual shell

**Use when.** A long command spans several display lines.

**Problem.** A long command spans several display lines. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Use the supported shell's continuation syntax or provide a single-line alternative; separate it from output.

**Example (illustrative).** A POSIX block uses backslash continuation while another shell has its own example.

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** Pasting the multiline block into the named shell parses one command.

**Evidence.** [Primary research lead](https://developers.google.com/style/code-syntax). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.
