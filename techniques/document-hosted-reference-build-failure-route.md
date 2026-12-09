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

**Result to check.** Inspect the released crate's hosted build status and accessible logs; identify the actual selected target, features and documented build restrictions. Generate documentation for a trusted exact-version fixture with the matching supported configuration and compare the result with the reader's required API.

**Evidence.** [Docs.rs build guidance](https://docs.rs/about/builds#diagnosing-failed-builds) and [metadata configuration](https://docs.rs/about/metadata). The host documents build diagnostics and package-specific configuration. Live sources inspected; target execution and README adoption remain unverified.

**Related technique.** [document documentation deployment failure location](document-documentation-deployment-failure-location.md). The general publication diagnostic distinguishes build and deployment failure; the docs.rs specialization identifies the crate-specific hosted failure and a version/target/feature-matched local reference route.
