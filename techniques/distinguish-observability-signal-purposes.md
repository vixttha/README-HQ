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

**Limits.** Do not treat one signal as complete coverage of another or assume every SDK exports all signal types. The example is illustrative, not an executed result.

**Result to check.** Generate one synthetic request in a disposable application, then inspect each declared signal through its documented route. State which signals record timing, counts or events and which are absent.

**Evidence.** [OpenTelemetry commit-pinned documentation](https://github.com/open-telemetry/opentelemetry.io/blob/183b94bdc77ff12a9da51b7aeb58eac2492d555c/content/en/docs/concepts/signals/_index.md). Different signals provide different perspectives on system behavior; a project may not implement all of them. Source mechanism inspected; target execution and README adoption remain unverified.
