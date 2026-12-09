<!-- catalog
{
  "title": "Distinguish module cache from vendored sources",
  "summary": "Describe the actual dependency source and explain which local state is disposable.",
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
  "use_when": "A Go build can use local cached or vendored dependencies."
}
-->

# Distinguish module cache from vendored sources

**Use when.** A Go build can use local cached or vendored dependencies.

**Problem.** A Go build can use local cached or vendored dependencies. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Describe the actual dependency source and explain which local state is disposable.

**Example (illustrative).** A module cache is not the same artifact as a committed vendor tree.

**Limits.** Module commands can still contact remote sources even when build commands use vendor mode. Do not delete a shared cache for a documentation check. The example is illustrative, not an executed result.

**Result to check.** In an authorized fixture, inspect `go env GOMODCACHE`, the vendor directory and the selected build flags. Run `go list -mod=vendor -deps -f '{{.Dir}}' ./...` and compare dependency paths with a separate module-mode run.

**Evidence.** [Official Go reference](https://go.dev/ref/mod#vendoring). Vendor mode uses checked-in dependency sources for builds instead of the module cache. Live reference; target execution and README adoption remain unverified.
