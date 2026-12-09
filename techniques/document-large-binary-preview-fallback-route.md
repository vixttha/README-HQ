<!-- catalog
{
  "title": "Document large binary preview fallback route",
  "summary": "Offer an authorized download and appropriate viewer route.",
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
  "use_when": "A repository contains assets without a usable preview."
}
-->

# Document large binary preview fallback route

**Use when.** A repository contains assets without a usable preview.

**Problem.** Readers think a failed preview means the asset is invalid.

**Practice.** Offer an authorized download and appropriate viewer route.

**Example (illustrative).** A design file opens in its native application.

**Limits.** Check the actual host renderer and supported file type. A static preview is not execution, validation of all bytes or proof that every data row is shown. The example is illustrative, not an executed result.

**Result to check.** Verify the downloaded fixture independently.

**Evidence.** [Primary research lead](https://docs.github.com/en/repositories/working-with-files/using-files/working-with-non-code-files). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
