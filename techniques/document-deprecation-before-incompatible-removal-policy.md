<!-- catalog
{
  "title": "Document deprecation before incompatible removal policy",
  "summary": "Record the deprecation release and planned replacement under project policy.",
  "tasks": [
    "handoff",
    "navigation"
  ],
  "tags": [
    "semver",
    "research-expansion",
    "expansion-v0110",
    "release-management"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A public feature is scheduled for removal."
}
-->

# Document deprecation before incompatible removal policy

**Use when.** A public feature is scheduled for removal.

**Problem.** Consumers miss the transition period.

**Practice.** Record the deprecation release and planned replacement under project policy.

**Example (illustrative).** An old command remains available during the documented transition.

**Limits.** Apply Semantic Versioning only where adopted and identify the precise public contract. Pre-1.0 releases and project-specific commitments differ; do not infer that version labels alone prove compatibility. The example is illustrative, not an executed result.

**Result to check.** For one public API fixture, compare the declared deprecation version, removal version, migration notice and compatibility policy; distinguish stable-major SemVer from project-specific pre-1.0 commitments.

**Evidence.** [Primary research lead](https://semver.org/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Source review (2026-12-08).** [Inspected reference](https://semver.org/spec/v2.0.0.html). SemVer 2.0.0 clauses 7 and 8 specify deprecation and incompatible change semantics for stable major versions. No target execution is asserted.

**Source reconciliation (2026-12-08).** [Clauses 7–8](https://semver.org/spec/v2.0.0.html). For a stable SemVer API, marking functionality deprecated requires a minor increment and incompatible public changes require a major increment; a replacement timetable is separate policy. Reference supports the stated mechanism only; no target execution or observed README outcome is asserted.

**Related technique.** [Give a deprecation notice a replacement and timeline](give-a-deprecation-notice-a-replacement-and-timeline.md). This record covers version-increment policy when SemVer is adopted; the linked technique covers the reader-facing migration notice. Avoid duplicate notices.
