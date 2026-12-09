<!-- catalog
{
  "title": "Document dynamic package metadata origin",
  "summary": "Identify dynamic fields and their authoritative inputs rather than presenting duplicated static values as canonical.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "python-packaging",
    "research-expansion",
    "python"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A package derives version or other metadata at build time."
}
-->

# Document dynamic package metadata origin

**Use when.** A package derives version or other metadata at build time.

**Problem.** A package derives version or other metadata at build time. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Identify dynamic fields and their authoritative inputs rather than presenting duplicated static values as canonical.

**Example (illustrative).** A version generated from a release tag is distinguished from the source filename.

**Limits.** Dynamic fields are backend-specific. Do not assume every backend supports every permitted extension or derive a version from an unrelated tag. The example is illustrative, not an executed result.

**Result to check.** Record the backend configuration and source inputs for each dynamic field. Build a wheel from the pinned fixture and compare its METADATA version and other dynamic values against those inputs. Flag disagreement rather than substituting a README value.

**Evidence.** [Official Python packaging reference](https://packaging.python.org/en/latest/specifications/pyproject-toml/#dynamic). Dynamic metadata identifies values supplied by a build backend; extensions to static list/table fields are governed by the specification. Live reference; target execution and README adoption remain unverified.
