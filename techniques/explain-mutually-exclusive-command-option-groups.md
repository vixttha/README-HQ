<!-- catalog
{
  "title": "Explain mutually exclusive command option groups",
  "summary": "List mutually exclusive flags and required selection if applicable.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "python-argparse",
    "research-expansion",
    "expansion-v0110"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A CLI exposes incompatible choices."
}
-->

# Explain mutually exclusive command option groups

**Use when.** A CLI exposes incompatible choices.

**Problem.** Readers combine options that cannot coexist.

**Practice.** List mutually exclusive flags and required selection if applicable.

**Example (illustrative).** JSON output and plain output cannot be selected together.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Run a conflicting fixture and inspect the error.

**Evidence.** [Primary research lead](https://docs.python.org/3/library/argparse.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
