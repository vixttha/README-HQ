<!-- catalog
{
  "title": "Map authentication requirements per operation",
  "summary": "Group operations by supported authentication method and necessary scope; link the actual contract.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "api"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "Public and authenticated API operations differ."
}
-->

# Map authentication requirements per operation

**Use when.** Public and authenticated API operations differ.

**Problem.** Public and authenticated API operations differ. Without a clear explanation, readers can select an incorrect route or misinterpret the result.

**Practice.** Group operations by supported authentication method and necessary scope; link the actual contract.

**Example (illustrative).** Public health route needs no token; a write route requires the documented write scope.

**Limits.** Adapt this to the actual target capability and platform; do not assert compatibility, rights or execution that have not been established.

**Result to check.** Compare a permitted and denied request using nonproduction credentials.

**Evidence.** Primary guidance: [oas documentation](https://spec.openapis.org/oas/v3.0.4.html). This is a proposed README adaptation, not an independently observed reader outcome.
