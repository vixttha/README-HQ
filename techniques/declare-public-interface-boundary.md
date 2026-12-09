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

**Problem.** A project versions public interfaces but also exposes internal implementation details. Missing documentation makes the reader's interpretation or next action ambiguous.

**Practice.** Link the declared public interface and state the compatibility policy for it; distinguish experimental and private interfaces.

**Example (illustrative).** Illustrative: documented CLI flags are public; private module functions are not stable interfaces.

**Limits.** Apply only where the stated condition holds. Do not claim evidence for untested environments, inaccessible inputs or unsupported variants.

**Result to check.** A reader can identify which interface is covered by version compatibility promises.

**Evidence.** Research leads, not a verified reader outcome: [Semantic Versioning 2.0.0](https://semver.org/)
