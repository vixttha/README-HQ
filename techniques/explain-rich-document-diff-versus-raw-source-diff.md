<!-- catalog
{
  "title": "Explain rich document diff versus raw source diff",
  "summary": "State which view establishes source changes and which helps visual review.",
  "tasks": [
    "handoff",
    "navigation"
  ],
  "tags": [
    "github-rendering",
    "research-expansion",
    "expansion-v0110",
    "git",
    "github"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A host offers rendered and textual views."
}
-->

# Explain rich document diff versus raw source diff

**Use when.** A host offers rendered and textual views.

**Problem.** Reviewers miss underlying markup differences.

**Practice.** State which view establishes source changes and which helps visual review.

**Example (illustrative).** A documentation edit is inspected in both views.

**Limits.** Check the actual host renderer and supported file type. A static preview is not execution, validation of all bytes or proof that every data row is shown. The example is illustrative, not an executed result.

**Result to check.** Compare raw and rendered differences.

**Evidence.** [Primary research lead](https://docs.github.com/en/repositories/working-with-files/using-files/working-with-non-code-files). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
