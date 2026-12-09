<!-- catalog
{
  "title": "Document platform-specific build constraints",
  "summary": "Name the relevant platform or build tags and explain how they affect the actual source selection.",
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
  "use_when": "A Go package selects source files by build constraints."
}
-->

# Document platform-specific build constraints

**Use when.** A Go package selects source files by build constraints.

**Problem.** A Go package selects source files by build constraints. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Name the relevant platform or build tags and explain how they affect the actual source selection.

**Example (illustrative).** A platform-specific implementation is selected for its supported target.

**Limits.** Cross-compilation does not establish runtime behavior on the target device. Do not assume every filename suffix is a valid build constraint. The example is illustrative, not an executed result.

**Result to check.** In an isolated fixture, record `go env GOOS GOARCH`, build tags, and `go list -json` GoFiles and IgnoredGoFiles for each supported configuration. Run the target test only where execution is available.

**Evidence.** [Official Go reference](https://pkg.go.dev/cmd/go#hdr-Build_constraints). Build constraints and filename suffixes affect which source files enter the build. Live reference; target execution and README adoption remain unverified.
