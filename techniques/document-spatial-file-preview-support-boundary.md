<!-- catalog
{
  "title": "Document spatial file preview support boundary",
  "summary": "Identify the supported preview format and an external inspection route.",
  "tasks": [
    "handoff",
    "navigation",
    "demo"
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
  "use_when": "A repository hosts geographic files."
}
-->

# Document spatial file preview support boundary

**Use when.** A repository hosts geographic files.

**Problem.** Readers assume every geometry and styling feature is rendered.

**Practice.** Identify the supported preview format and an external inspection route.

**Example (illustrative).** A GeoJSON sample is opened in the host viewer.

**Limits.** Check the actual host renderer and supported file type. A static preview is not execution, validation of all bytes or proof that every data row is shown. The example is illustrative, not an executed result.

**Result to check.** Compare the preview with a GIS inspection.

**Evidence.** [Primary research lead](https://docs.github.com/en/repositories/working-with-files/using-files/working-with-non-code-files). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
