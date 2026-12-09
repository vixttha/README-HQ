<!-- catalog
{
  "title": "Show API server selection rules",
  "summary": "Label environment and operation-specific base URLs; explain when a server variable changes the endpoint.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "api"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A contract exposes multiple server addresses."
}
-->

# Show API server selection rules

**Use when.** A contract exposes multiple server addresses.

**Problem.** A contract exposes multiple server addresses. Without a clear explanation, readers can select an incorrect route or misinterpret the result.

**Practice.** Label environment and operation-specific base URLs; explain when a server variable changes the endpoint.

**Example (illustrative).** Use sandbox for a first request and the production URL only for authorized use.

**Limits.** Adapt this to the actual target capability and platform; do not assert compatibility, rights or execution that have not been established.

**Result to check.** The example targets the stated server, not an unintended production host.

**Evidence.** Primary guidance: [oas documentation](https://spec.openapis.org/oas/v3.0.4.html). This is a proposed README adaptation, not an independently observed reader outcome.
