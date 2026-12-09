<!-- catalog
{
  "title": "Document debug versus release signing fingerprint",
  "summary": "List the non-secret certificate fingerprint expected for each supported variant.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "android-signing",
    "research-expansion",
    "expansion-v016",
    "application"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "Different Android variants use different signing identities."
}
-->

# Document debug versus release signing fingerprint

**Use when.** Different Android variants use different signing identities.

**Problem.** A callback works for debug but fails for release because of certificate association.

**Practice.** List the non-secret certificate fingerprint expected for each supported variant.

**Example (illustrative).** The test backend registers the lab debug certificate separately.

**Limits.** Document public certificate fingerprints and secret input names only. Test with approved disposable signing material; upload keys and installed-app signing keys serve different purposes. The example is illustrative, not an executed result.

**Result to check.** Inspect the signing report and match the integration configuration.

**Evidence.** [Primary research lead](https://developer.android.com/studio/publish/app-signing). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
