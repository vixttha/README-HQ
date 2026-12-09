<!-- catalog
{
  "title": "Document signing configuration secret location boundary",
  "summary": "Explain which local or CI secret inputs the signing route expects without exposing credentials.",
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
  "use_when": "An Android build requires credentials to sign a release."
}
-->

# Document signing configuration secret location boundary

**Use when.** An Android build requires credentials to sign a release.

**Problem.** Contributors may commit signing passwords into reusable build instructions.

**Practice.** Explain which local or CI secret inputs the signing route expects without exposing credentials.

**Example (illustrative).** The release workflow retrieves signing material from its configured secret store.

**Limits.** Document public certificate fingerprints and secret input names only. Test with approved disposable signing material; upload keys and installed-app signing keys serve different purposes. The example is illustrative, not an executed result.

**Result to check.** Inspect the workflow references and verify a disposable signing fixture.

**Evidence.** [Primary research lead](https://developer.android.com/studio/publish/app-signing). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
