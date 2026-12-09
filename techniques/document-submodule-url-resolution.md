<!-- catalog
{
  "title": "Document submodule URL resolution",
  "summary": "Explain the supported remote resolution context and authorized retrieval requirements.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "git-dependencies",
    "research-expansion",
    "git",
    "github"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A submodule uses a relative or configured remote URL."
}
-->

# Document submodule URL resolution

**Use when.** A submodule uses a relative or configured remote URL.

**Problem.** A relative submodule URL may resolve differently after a fork or remote change.

**Practice.** Explain the supported remote resolution context and authorized retrieval requirements.

**Example (illustrative).** A relative dependency URL resolves in relation to the parent's configured remote.

**Limits.** Inspect exact parent and dependency refs and authorized object access. Test initialization or fetch in an isolated checkout; do not advance a dependency pin when the reader only intends to materialize it. The illustrative example is not an executed result.

**Result to check.** In a disposable fork fixture, compare the intended `.gitmodules` URL with the initialized local `submodule.<name>.url` setting. Redact credentials and verify the authorized destination before fetching.

**Evidence.** [Git manual, live reference](https://git-scm.com/docs/git-submodule) — Init; add. Relative URLs depend on the parent's default remote; initialization can retain pre-existing local configuration. Mechanism inspected; README adoption and target execution remain unverified.
