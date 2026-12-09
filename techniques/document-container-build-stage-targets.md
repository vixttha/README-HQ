<!-- catalog
{
  "title": "Document container build stage targets",
  "summary": "Explain which target is for development, test or runtime and which artifact each emits.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "containers",
    "docker",
    "container"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A container build exposes multiple named stages or targets."
}
-->

# Document container build stage targets

**Use when.** A container build exposes multiple named stages or targets.

**Problem.** A container build exposes multiple named stages or targets. Without a clear explanation, readers can select an incorrect route or misinterpret the result.

**Practice.** Explain which target is for development, test or runtime and which artifact each emits.

**Example (illustrative).** A test target contains tooling that the runtime stage intentionally omits.

**Limits.** Adapt this to the actual target capability and platform; do not assert compatibility, rights or execution that have not been established.

**Result to check.** Build the documented target and inspect the resulting image's intended contents.

**Evidence.** Primary guidance: [stages documentation](https://docs.docker.com/guides/lab-building-images/). This is a proposed README adaptation, not an independently observed reader outcome.
