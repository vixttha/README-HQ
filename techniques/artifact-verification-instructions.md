<!-- catalog
{
  "title": "Artifact verification instructions",
  "summary": "Explain how to compare a downloaded artifact with its recorded digest.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "verification",
    "release-evidence"
  ],
  "aliases": [
    "download checksum verification"
  ],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A downloadable artifact has a documented digest or signature."
}
-->

# Artifact verification instructions

**Use when.** A downloadable artifact has a documented digest or signature.

**Reader task.** Verification and trust.

**Problem.** A successful download does not establish that the retrieved bytes are the intended release artifact.

**Practice.** Explain how to compare a downloaded artifact with its recorded digest.

**Example (illustrative).** Link the trusted digest and show how to compare it with the downloaded file.

**Limits.** Use a trustworthy expected digest or signature and name its scope. A checksum alone does not establish the publisher's identity if the checksum source is untrusted.

**Result to check.** A valid file matches and a modified fixture is rejected by the documented procedure.

**Evidence.** Illustrative practice. Add a project example or test result when this technique is evaluated.
