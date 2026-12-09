<!-- catalog
{
  "title": "Document structured API error responses",
  "summary": "List stable error fields, machine-readable codes, status, and the client's next action for representative failures.",
  "tasks": [
    "first-result"
  ],
  "tags": [
    "api"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "Clients need to distinguish failures with the same status code."
}
-->

# Document structured API error responses

**Use when.** Clients need to distinguish failures with the same status code.

**Problem.** Clients need to distinguish failures with the same status code. Without a clear explanation, readers can select an incorrect route or misinterpret the result.

**Practice.** List stable error fields, machine-readable codes, status, and the client's next action for representative failures.

**Example (illustrative).** A validation error names the invalid field; an authorization error does not expose private data.

**Limits.** Adapt this to the actual target capability and platform; do not assert compatibility, rights or execution that have not been established.

**Result to check.** A failed sample request returns the documented error shape.

**Evidence.** Primary guidance: [oas documentation](https://spec.openapis.org/oas/v3.0.4.html). This is a proposed README adaptation, not an independently observed reader outcome.
