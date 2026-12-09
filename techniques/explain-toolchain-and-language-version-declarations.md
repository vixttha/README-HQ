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

**Limits.** Automatic toolchain selection can acquire another version. Do not treat the declared language version as proof of the toolchain actually used. The example is illustrative, not an executed result.

**Result to check.** Compare the go.mod go and toolchain directives with `go version` and the actual CI toolchain. Record GOTOOLCHAIN policy and whether an approved fixture builds without unexpected toolchain acquisition.

**Evidence.** [Official Go reference](https://go.dev/doc/toolchain). The go directive and toolchain selection have different roles in version compatibility. Live reference; target execution and README adoption remain unverified.
