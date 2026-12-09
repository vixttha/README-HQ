<!-- catalog
{
  "title": "Document workspace membership boundaries",
  "summary": "Identify the modules included by the workspace and distinguish workspace development from individual module consumption.",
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
  "use_when": "A Go workspace spans several modules."
}
-->

# Document workspace membership boundaries

**Use when.** A Go workspace spans several modules.

**Problem.** A Go workspace spans several modules. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Identify the modules included by the workspace and distinguish workspace development from individual module consumption.

**Example (illustrative).** A sibling service is included only in the development workspace.

**Limits.** Local workspace replacements can hide missing published dependencies. Do not rewrite workspace membership in an existing checkout during inspection. The example is illustrative, not an executed result.

**Result to check.** Inspect `go env GOWORK` and the workspace use directives. Compare `go list -m all` in the workspace with an individual module using `GOWORK=off` in a disposable environment. Record dependency selection and consumer test results separately.

**Evidence.** [Official Go reference](https://go.dev/ref/mod#workspaces). Workspace mode treats selected local modules as main modules. Live reference; target execution and README adoption remain unverified.
