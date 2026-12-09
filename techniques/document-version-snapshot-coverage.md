<!-- catalog
{
  "title": "Document version snapshot coverage",
  "summary": "Identify which configuration belongs to the version and which remains external.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "lambda-versions",
    "research-expansion",
    "expansion-v017",
    "aws",
    "cloud"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A function publishes a code and configuration snapshot."
}
-->

# Document version snapshot coverage

**Use when.** A function publishes a code and configuration snapshot.

**Problem.** Maintainers assume every surrounding resource is frozen.

**Practice.** Identify which configuration belongs to the version and which remains external.

**Example (illustrative).** External database data is not frozen by publishing a function.

**Limits.** Use exact published version identities and inspect external dependencies separately. Publishing a version does not freeze data stores or other resources outside the function configuration. The example is illustrative, not an executed result.

**Result to check.** Compare deployed version configuration with external dependency settings.

**Evidence.** [Primary research lead](https://docs.aws.amazon.com/lambda/latest/dg/configuration-versions.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
