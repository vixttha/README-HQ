<!-- catalog
{
  "title": "Document manifest merge contribution provenance",
  "summary": "Point to the merge report and identify the contributing source set or dependency.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "android-manifest",
    "research-expansion",
    "expansion-v016",
    "application"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "An Android build resolves conflicting manifest declarations."
}
-->

# Document manifest merge contribution provenance

**Use when.** An Android build resolves conflicting manifest declarations.

**Problem.** Maintainers cannot identify the source of a resulting attribute.

**Practice.** Point to the merge report and identify the contributing source set or dependency.

**Example (illustrative).** The final activity attribute comes from a variant-specific manifest.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Inspect the merge report for the fixture attribute.

**Evidence.** [Primary research lead](https://developer.android.com/build/manage-manifests). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
