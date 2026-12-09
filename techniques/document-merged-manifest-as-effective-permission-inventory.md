<!-- catalog
{
  "title": "Document merged manifest as effective permission inventory",
  "summary": "Route readers to the merged manifest for the selected variant.",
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
  "use_when": "A build combines manifests from several source sets and dependencies."
}
-->

# Document merged manifest as effective permission inventory

**Use when.** A build combines manifests from several source sets and dependencies.

**Problem.** The source manifest alone may omit permissions present in the packaged app.

**Practice.** Route readers to the merged manifest for the selected variant.

**Example (illustrative).** A debug-only permission appears in the effective debug manifest but not release.

**Limits.** Inspect the merged manifest for the exact build variant. Source manifests alone do not establish effective permissions, resolved placeholders or merged attribute provenance. The example is illustrative, not an executed result.

**Result to check.** Inspect merged manifests for the documented variants.

**Evidence.** [Primary research lead](https://developer.android.com/build/manage-manifests). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
