<!-- catalog
{
  "title": "Document Android build variant to artifact relationship",
  "summary": "Map supported variant names to their intended environment and output location.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "android-distribution",
    "research-expansion",
    "expansion-v016",
    "application"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "An application defines product flavors and build types."
}
-->

# Document Android build variant to artifact relationship

**Use when.** An application defines product flavors and build types.

**Problem.** Readers install an artifact intended for another environment.

**Practice.** Map supported variant names to their intended environment and output location.

**Example (illustrative).** The labDebug artifact uses the lab backend while productionRelease uses production.

**Limits.** Use the actual application ID, variant, signing identity and supported installation route. An app bundle, test APK and store-distributed installation are not interchangeable. The example is illustrative, not an executed result.

**Result to check.** Inspect the artifact variant and its non-secret configuration.

**Evidence.** [Primary research lead](https://developer.android.com/build/build-for-release). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
