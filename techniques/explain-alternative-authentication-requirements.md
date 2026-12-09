<!-- catalog
{
  "title": "Explain alternative authentication requirements",
  "summary": "Separate either-or credential choices from requirements that must be satisfied together.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "api"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A contract supports alternative or jointly required credentials."
}
-->

# Explain alternative authentication requirements

**Use when.** A contract supports alternative or jointly required credentials.

**Problem.** A contract supports alternative or jointly required credentials. Without a clear explanation, readers can select an incorrect route or misinterpret the result.

**Practice.** Separate either-or credential choices from requirements that must be satisfied together.

**Example (illustrative).** A route supports a token or API key; a different route requires two documented mechanisms.

**Limits.** Adapt this to the actual target capability and platform; do not assert compatibility, rights or execution that have not been established.

**Result to check.** Test each stated valid option and one incomplete credential set.

**Evidence.** Primary guidance: [oas documentation](https://spec.openapis.org/oas/v3.0.4.html). This is a proposed README adaptation, not an independently observed reader outcome.
