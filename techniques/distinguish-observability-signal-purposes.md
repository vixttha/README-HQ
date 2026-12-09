<!-- catalog
{
  "title": "Distinguish observability signal purposes",
  "summary": "Explain which operational questions each actually supported signal answers and link the applicable inspection route.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "telemetry",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A product emits metrics, logs and traces."
}
-->

# Distinguish observability signal purposes

**Use when.** A product emits metrics, logs and traces.

**Problem.** A metric, trace or log answers different operational questions; presenting them as interchangeable hides evidence gaps.

**Practice.** Explain which operational questions each actually supported signal answers and link the applicable inspection route.

**Example (illustrative).** A metric summarizes request rate while a trace follows an individual request.

**Limits.** Use a non-production collector and synthetic signals when testing. Sampling and delivery failure can limit evidence; redact credentials and sensitive payload attributes. The illustrative example is not an executed result.

**Result to check.** Locate each supported signal for the same disposable request.

**Evidence.** [Primary research lead](https://opentelemetry.io/docs/concepts/). Proposed documentation adaptation, not an independently executed target check.
