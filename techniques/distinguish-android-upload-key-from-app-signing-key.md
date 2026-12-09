<!-- catalog
{
  "title": "Distinguish Android upload key from app signing key",
  "summary": "Name the purpose of each key and which public fingerprint is needed for integration.",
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
  "use_when": "An app distribution service manages the signing key separately from upload credentials."
}
-->

# Distinguish Android upload key from app signing key

**Use when.** An app distribution service manages the signing key separately from upload credentials.

**Problem.** Maintainers provide an upload certificate where the installed app certificate is required.

**Practice.** Name the purpose of each key and which public fingerprint is needed for integration.

**Example (illustrative).** A service integration uses the installed app signing certificate rather than the upload certificate.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Compare the approved public fingerprint with distribution metadata.

**Evidence.** [Primary research lead](https://developer.android.com/studio/publish/app-signing). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
