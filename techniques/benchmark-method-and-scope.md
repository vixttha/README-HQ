<!-- catalog
{
  "title": "Benchmark method and scope",
  "summary": "Describe the workload, environment, revision, and units beside a performance result.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "verification",
    "reproduction"
  ],
  "aliases": [
    "reproducible benchmark setup"
  ],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A performance number would be misleading without its workload or conditions."
}
-->

# Benchmark method and scope

**Use when.** A performance number would be misleading without its workload or conditions.

**Reader task.** Verification and trust.

**Problem.** A performance figure without workload and environment context can lead readers to make unsupported comparisons.

**Practice.** Describe the workload, environment, revision, and units beside a performance result.

**Example (illustrative).** Record the dataset, hardware, revisions, command, and units next to the latency comparison.

**Limits.** Use matched units, workloads, revisions and conditions. Report variability and exclusions where relevant; avoid claiming results transfer to untested systems.

**Result to check.** A reader can rerun the workload and interpret the reported values.

**Evidence.** Illustrative practice. Add a project example or test result when this technique is evaluated.
