<!-- catalog
{
  "title": "Document hosted reference build failure route",
  "summary": "Link the hosted build status and a version-matched local generation alternative.",
  "tasks": [
    "navigation",
    "verification"
  ],
  "tags": [
    "rustdoc-hosting",
    "research-expansion",
    "expansion-v016"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A registry's docs build fails while the package itself exists."
}
-->

# Document hosted reference build failure route

**Use when.** A registry's docs build fails while the package itself exists.

**Problem.** Consumers cannot find a reference for the released version.

**Practice.** Link the hosted build status and a version-matched local generation alternative.

**Example (illustrative).** A failed hosted build links a local cargo doc route for the same crate release.

**Limits.** Match crate version, target and features used by the hosted documentation. A generated reference can expose APIs unavailable under default consumer features; compile the actual example. The example is illustrative, not an executed result.

**Result to check.** Inspect the build status and generate the reference in the documented fixture.

**Evidence.** [Primary research lead](https://docs.rs/about/metadata). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
