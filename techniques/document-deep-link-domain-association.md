<!-- catalog
{
  "title": "Document deep-link domain association",
  "summary": "Identify the domain association, relevant app identity, and a supported verification route.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "mobile"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A mobile app claims verified links from a web domain."
}
-->

# Document deep-link domain association

**Use when.** A mobile app claims verified links from a web domain.

**Problem.** A mobile app claims verified links from a web domain. Without a clear explanation, readers can select an incorrect route or misinterpret the result.

**Practice.** Identify the domain association, relevant app identity, and a supported verification route.

**Example (illustrative).** An example domain opens the intended app only after association is verified.

**Limits.** Adapt this to the actual target capability and platform; do not assert compatibility, rights or execution that have not been established.

**Result to check.** Inspect verification status on a test device and follow a benign link.

**Evidence.** Primary guidance: [links documentation](https://developer.android.com/training/app-links/verify-applinks). This is a proposed README adaptation, not an independently observed reader outcome.
