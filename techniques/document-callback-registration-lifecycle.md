<!-- catalog
{
  "title": "Document callback registration lifecycle",
  "summary": "Explain how a callback destination is supplied, when callbacks occur, and how registration is removed if supported.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "api"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "An API sends asynchronous callbacks tied to a client operation."
}
-->

# Document callback registration lifecycle

**Use when.** An API sends asynchronous callbacks tied to a client operation.

**Problem.** An API sends asynchronous callbacks tied to a client operation. Without a clear explanation, readers can select an incorrect route or misinterpret the result.

**Practice.** Explain how a callback destination is supplied, when callbacks occur, and how registration is removed if supported.

**Example (illustrative).** A job creation request includes a callback URL; the callback contract is linked separately.

**Limits.** Adapt this to the actual target capability and platform; do not assert compatibility, rights or execution that have not been established.

**Result to check.** A disposable registration receives the documented callback and is cleaned up.

**Evidence.** Primary guidance: [oas documentation](https://spec.openapis.org/oas/v3.0.4.html). This is a proposed README adaptation, not an independently observed reader outcome.
