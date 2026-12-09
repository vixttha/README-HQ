<!-- catalog
{
  "title": "Declare the public interface boundary",
  "summary": "Identify which APIs carry compatibility commitments and which are internal.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "compatibility"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A project versions public interfaces but also exposes internal implementation details."
}
-->

# Declare the public interface boundary

**Use when.** A project versions public interfaces but also exposes internal implementation details.

**Problem.** Users cannot determine which interfaces are stable or whether a proposed change violates a compatibility commitment.

**Practice.** Link the public contract, identify experimental and private interfaces, and state the actual compatibility policy. For SemVer projects, classify version increments against this declared surface rather than implementation changes alone.

**Example (illustrative).** Illustrative: documented CLI flags are public; private module functions are not stable interfaces.

**Limits.** Semantic Versioning 2.0.0 is applicable only when adopted. Pre-1.0 projects can have different commitments; avoid treating all internal names or incidental output as stable.

**Result to check.** Choose a documented public interface and an internal detail; verify how the project's version policy classifies a change to each.

**Evidence.** Research leads, not a verified reader outcome: [Semantic Versioning 2.0.0](https://semver.org/)

**Source review (2026-12-08).** [Semantic Versioning 2.0.0, clauses 1 and 4–8](https://semver.org/spec/v2.0.0.html). Version-specific specification reviewed; no target execution asserted.

**Source reconciliation (2026-12-08).** [Clause 1](https://semver.org/spec/v2.0.0.html). The specification requires a declared public API when adopting SemVer. Reference supports the stated mechanism only; no target execution or observed README outcome is asserted.
