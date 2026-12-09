<!-- catalog
{
  "title": "Distinguish Android app bundle from directly installable APK",
  "summary": "Label store upload artifacts and direct installation artifacts separately.",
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
  "use_when": "A project publishes app bundles and APK files."
}
-->

# Distinguish Android app bundle from directly installable APK

**Use when.** A project publishes app bundles and APK files.

**Problem.** A reader attempts to install the app bundle as if it were a standalone APK.

**Practice.** Label store upload artifacts and direct installation artifacts separately.

**Example (illustrative).** The release bundle is for store submission; a test APK is for direct device installation.

**Limits.** Use the actual application ID, variant, signing identity and supported installation route. An app bundle, test APK and store-distributed installation are not interchangeable. The example is illustrative, not an executed result.

**Result to check.** Inspect the artifact types and exercise the supported test installation.

**Evidence.** [Primary research lead](https://developer.android.com/build/build-for-release). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
