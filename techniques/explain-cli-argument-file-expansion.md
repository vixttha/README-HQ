<!-- catalog
{
  "title": "Explain CLI argument file expansion",
  "summary": "Specify the configured prefix and argument file parsing rules.",
  "tasks": [
    "handoff",
    "quickstart"
  ],
  "tags": [
    "python-argparse",
    "research-expansion",
    "expansion-v0110",
    "python"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A parser reads arguments from a file."
}
-->

# Explain CLI argument file expansion

**Use when.** A parser reads arguments from a file.

**Problem.** Readers assume file content is always shell syntax.

**Practice.** Specify the configured prefix and argument file parsing rules.

**Example (illustrative).** An argument list file supplies test options.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Compare parsed values with the direct invocation.

**Evidence.** [Primary research lead](https://docs.python.org/3/library/argparse.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
