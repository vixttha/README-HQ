<!-- catalog
{
  "title": "Explain vendor-mode dependency selection",
  "summary": "State when the build reads vendored dependencies and the supported refresh route.",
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
  "use_when": "A Go repository maintains a vendor directory."
}
-->

# Explain vendor-mode dependency selection

**Use when.** A Go repository maintains a vendor directory.

**Problem.** A Go repository maintains a vendor directory. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** State when the build reads vendored dependencies and the supported refresh route.

**Example (illustrative).** A pinned offline build uses the committed vendor inventory.

**Limits.** Do not assume vendor mode applies to every Go subcommand or workspace configuration. A stale vendor inventory may cause a build failure. The example is illustrative, not an executed result.

**Result to check.** Inspect vendor/modules.txt and the documented Go version; run `go test -mod=vendor ./...` in a disposable fixture with required dependencies already available. If regeneration is authorized, compare the reviewed vendor diff separately.

**Evidence.** [Official Go reference](https://go.dev/ref/mod#vendoring). Explicit vendor mode and automatic selection depend on the active module or workspace configuration. Live reference; target execution and README adoption remain unverified.
