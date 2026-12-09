<!-- catalog
{
  "title": "Document major-version import paths",
  "summary": "Show the actual module and import paths for the selected major version, not just its tag.",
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
  "use_when": "A Go module has multiple semantic major releases."
}
-->

# Document major-version import paths

**Use when.** A Go module has multiple semantic major releases.

**Problem.** A Go module has multiple semantic major releases. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Show the actual module and import paths for the selected major version, not just its tag.

**Example (illustrative).** A version-two module uses its declared major-version import path.

**Limits.** Do not derive an import path from the Git tag alone. Account for legacy and gopkg.in conventions where applicable. The example is illustrative, not an executed result.

**Result to check.** Inspect the module directive and actual consumer imports for the chosen version. Compile a minimal consumer in a disposable fixture and confirm the intended module path with `go list -m`.

**Evidence.** [Official Go reference](https://go.dev/ref/mod#major-version-suffixes). Major versions from v2 normally require the major suffix in module paths, subject to documented exceptions. Live reference; target execution and README adoption remain unverified.
