<!-- catalog
{
  "title": "Document denied or revoked permission behavior",
  "summary": "Explain the actual fallback, unavailable action and supported settings route without promising unsupported functionality.",
  "tasks": [
    "first-result"
  ],
  "tags": [
    "mobile"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A user may deny or revoke an app permission."
}
-->

# Document denied or revoked permission behavior

**Use when.** A user may deny or revoke an app permission.

**Problem.** A user may deny or revoke an app permission. Without a clear explanation, readers can select an incorrect route or misinterpret the result.

**Practice.** Explain the actual fallback, unavailable action and supported settings route without promising unsupported functionality.

**Example (illustrative).** The reader can import a file when camera access is denied if file import exists.

**Limits.** Adapt this to the actual target capability and platform; do not assert compatibility, rights or execution that have not been established.

**Result to check.** Deny and revoke permission on a disposable device or emulator and inspect the result.

**Evidence.** Primary guidance: [denial documentation](https://developer.android.com/training/permissions/usage-notes). This is a proposed README adaptation, not an independently observed reader outcome.
