<!-- catalog
{
  "title": "Document offline attestation trust material",
  "summary": "List the actual retained bundle and trusted-root inputs and the supported offline verification command.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "supply-chain"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A consumer must verify artifact attestations without network access."
}
-->

# Document offline attestation trust material

**Use when.** A consumer must verify artifact attestations without network access.

**Problem.** A consumer must verify artifact attestations without network access. Without a clear explanation, readers can select an incorrect route or misinterpret the result.

**Practice.** List the actual retained bundle and trusted-root inputs and the supported offline verification command.

**Example (illustrative).** A fixture binary is accompanied by a verification bundle and trust material obtained through the approved route.

**Limits.** Adapt this to the actual target capability and platform; do not assert compatibility, rights or execution that have not been established.

**Result to check.** Disconnect network access and verify the exact fixture; distinguish integrity failure from missing trust inputs.

**Evidence.** Primary guidance: [offattest documentation](https://docs.github.com/en/actions/how-tos/secure-your-work/use-artifact-attestations/verify-attestations-offline). This is a proposed README adaptation, not an independently observed reader outcome.
