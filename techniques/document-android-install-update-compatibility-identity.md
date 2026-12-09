<!-- catalog
{
  "title": "Document Android install update compatibility identity",
  "summary": "State the application identity, signing expectations and whether a fresh test install is required.",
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
  "use_when": "A device already has an earlier or differently signed app installed."
}
-->

# Document Android install update compatibility identity

**Use when.** A device already has an earlier or differently signed app installed.

**Problem.** A replacement artifact may not update the existing installation.

**Practice.** State the application identity, signing expectations and whether a fresh test install is required.

**Example (illustrative).** The lab variant uses its own application ID and does not replace the production app.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Install the supported test variant and inspect its application identity.

**Evidence.** [Primary research lead](https://developer.android.com/build/build-for-release). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
