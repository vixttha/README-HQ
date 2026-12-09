<!-- catalog
{
  "title": "Explain toolchain and language-version declarations",
  "summary": "Distinguish the language requirement from the actual toolchain used to build and test.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "go-modules",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A Go module declares a language version and may suggest a toolchain."
}
-->

# Explain toolchain and language-version declarations

**Use when.** A Go module declares a language version and may suggest a toolchain.

**Problem.** A Go module declares a language version and may suggest a toolchain. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Distinguish the language requirement from the actual toolchain used to build and test.

**Example (illustrative).** A module declares a language version while CI records a newer compatible toolchain.

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** Inspect the module declaration and actual build version.

**Evidence.** [Primary research lead](https://go.dev/ref/mod). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.
