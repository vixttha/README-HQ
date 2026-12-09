<!-- catalog
{
  "title": "Document citation file discovery route",
  "summary": "Link the actual citation file and distinguish the hosting UI's citation route from prose instructions.",
  "tasks": [
    "navigation"
  ],
  "tags": [
    "repository-discovery",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "observed",
  "status": "active",
  "use_when": "A host surfaces machine-readable citation metadata."
}
-->

# Document citation file discovery route

**Use when.** A host surfaces machine-readable citation metadata.

**Problem.** Researchers may cite an arbitrary branch or homepage when a dedicated citation record establishes the intended citation.

**Practice.** Link the actual citation file and distinguish the hosting UI's citation route from prose instructions.

**Example (illustrative).** A repository links its CITATION.cff and the host's citation control when available.

**Limits.** Compare the actual repository settings, enabled features and published destinations. Do not assume that a similarly named fork, owner profile or template has the same support policy. The illustrative example is not an executed result.

**Result to check.** At the exact target default branch, inspect CITATION.cff and the host citation UI; verify the project title, version and citation match, without inventing metadata.

**Evidence.** [Primary research lead](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository). Proposed documentation adaptation, not an independently executed target check.

**Source reconciliation (2026-12-08).** [Repository citation UI](https://github.com/github/docs/blob/1786ead80137c817211938e68b02e3cf23b848dd/content/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-citation-files.md#L66). The guide explicitly documents the generated citation link and gives a root-level file example. Observed in pinned source documentation; reader outcome not executed.

**Related technique.** [citation instructions](citation-instructions.md). This record is specifically about finding a host's machine-readable citation file and generated UI; the general citation practice concerns choosing the appropriate release citation regardless of host.
