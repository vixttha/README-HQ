<!-- catalog
{
  "title": "Safe configuration example",
  "summary": "Use labeled placeholders and explain where values belong.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "onboarding",
    "configuration"
  ],
  "aliases": [
    "configuration starter template"
  ],
  "evidence": "unverified",
  "status": "active",
  "use_when": "Readers need a working configuration without including credentials or production defaults."
}
-->

# Safe configuration example

**Use when.** Readers need a working configuration without including credentials or production defaults.

**Reader task.** Quickstart and adoption.

**Problem.** An example may accidentally expose a secret or direct a reader toward production services.

**Practice.** Use labeled placeholders and explain where values belong.

**Example (illustrative).** Use a local test endpoint and a named environment variable for the API token.

**Limits.** Use clearly marked synthetic placeholders and safe endpoints. Explain secret storage and minimum permissions without placing actual credentials in the README.

**Result to check.** The example works with test values and contains no real credentials.

**Evidence.** Illustrative practice. Add a project example or test result when this technique is evaluated.
