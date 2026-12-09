<!-- catalog
{
  "title": "Document build-time manifest placeholder substitution",
  "summary": "Document the effective non-secret value per variant and where it originates.",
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
  "use_when": "A variant fills manifest values from build configuration."
}
-->

# Document build-time manifest placeholder substitution

**Use when.** A variant fills manifest values from build configuration.

**Problem.** Readers copy an unresolved placeholder into integration settings.

**Practice.** Document the effective non-secret value per variant and where it originates.

**Example (illustrative).** A deep-link host placeholder resolves to the lab domain for the lab variant.

**Limits.** Inspect the merged manifest for the exact build variant. Source manifests alone do not establish effective permissions, resolved placeholders or merged attribute provenance. The example is illustrative, not an executed result.

**Result to check.** Inspect the selected variant's merged manifest.

**Evidence.** [Primary research lead](https://developer.android.com/build/manage-manifests). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
