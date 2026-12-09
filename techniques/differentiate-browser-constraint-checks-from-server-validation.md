<!-- catalog
{
  "title": "Differentiate browser constraint checks from server validation",
  "summary": "Explain why server-side acceptance remains a separate contract.",
  "tasks": [
    "handoff",
    "quickstart",
    "verification",
    "first-result"
  ],
  "tags": [
    "html-validation",
    "research-expansion",
    "expansion-v019",
    "web-app",
    "javascript"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A form uses built-in HTML validation."
}
-->

# Differentiate browser constraint checks from server validation

**Use when.** A form uses built-in HTML validation.

**Problem.** Direct API callers can bypass browser form checks and submit invalid data.

**Practice.** Explain why server-side acceptance remains a separate contract.

**Example (illustrative).** A required field blocks ordinary form submission but the API validates independently.

**Limits.** Test the actual browser and API separately. Browser constraint validation is a usability mechanism, not a security boundary; server validation must be enforced independently. The example is illustrative, not an executed result.

**Result to check.** Test both the browser and the test endpoint.

**Evidence.** [Primary research lead](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Constraint_validation). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
