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

**Problem.** Editing generated configuration instead of its source can create a fix that disappears on the next build.

**Practice.** Link the authored configuration and name the generated output readers can inspect.

**Example (illustrative).** An overlay is authored; the merged device description is a build result.

**Limits.** Use the exact supported board revision, peripheral configuration and manufacturer limits. A simulator or successful build does not establish safe physical wiring or device behavior. The illustrative example is not an executed result.

**Result to check.** Inspect the generated description after a clean build.

**Evidence.** [Primary research lead](https://docs.zephyrproject.org/latest/samples/drivers/adc/adc_dt/README.html). Proposed documentation adaptation, not an independently executed target check.
