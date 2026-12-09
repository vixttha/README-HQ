<!-- catalog
{
  "title": "Distinguish generated hardware configuration from source inputs",
  "summary": "Link the authored configuration and name the generated output readers can inspect.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "embedded",
    "research-expansion",
    "hardware"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A build emits resolved hardware descriptions."
}
-->

# Distinguish generated hardware configuration from source inputs

**Use when.** A build emits resolved hardware descriptions.

**Problem.** A build emits resolved hardware descriptions. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Link the authored configuration and name the generated output readers can inspect.

**Example (illustrative).** An overlay is authored; the merged device description is a build result.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect the generated description after a clean build.

**Evidence.** [Primary research lead](https://docs.zephyrproject.org/latest/samples/drivers/adc/adc_dt/README.html). Proposed documentation adaptation, not an independently executed target check.
