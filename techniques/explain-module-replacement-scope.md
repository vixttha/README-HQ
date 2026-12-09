<!-- catalog
{
  "title": "Explain module replacement scope",
  "summary": "Distinguish local replacement from dependency metadata used by consumers.",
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
  "use_when": "A Go workspace uses replace directives for development."
}
-->

# Explain module replacement scope

**Use when.** A Go workspace uses replace directives for development.

**Problem.** A Go workspace uses replace directives for development. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Distinguish local replacement from dependency metadata used by consumers.

**Example (illustrative).** A development root replaces a dependency with a sibling directory; external consumers do not inherit that root choice.

**Limits.** Local filesystem replacements are not portable distribution paths. Workspace replacement rules may override module settings. The example is illustrative, not an executed result.

**Result to check.** Inspect the effective replacement in `go list -m -json all` and the relevant go.mod or go.work declaration. Test an independent consumer without the local override to reveal missing published dependencies.

**Evidence.** [Official Go reference](https://go.dev/ref/mod#go-mod-file-replace). Main-module replacements affect local resolution; dependent modules' replacements are not inherited by consumers. Live reference; target execution and README adoption remain unverified.
