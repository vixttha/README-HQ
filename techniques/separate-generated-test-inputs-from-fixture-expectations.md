<!-- catalog
{
  "title": "Separate generated test inputs from fixture expectations",
  "summary": "Record the generation configuration separately from the expected invariant or oracle.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "test-design",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A suite generates inputs dynamically."
}
-->

# Separate generated test inputs from fixture expectations

**Use when.** A suite generates inputs dynamically.

**Problem.** An input generator can conceal an incorrect oracle when both derive their result from the same implementation.

**Practice.** Record the generation configuration separately from the expected invariant or oracle.

**Example (illustrative).** A generated sequence is checked against a specified property rather than a fixed copied output.

**Limits.** Pytest parametrization is not itself a property-testing engine or a guarantee of reproducibility. Record any actual random seed, strategy and shrink behavior only when the target supports them. The example is illustrative, not an executed result.

**Result to check.** For a trusted generated-case fixture, record the generator configuration and selected cases separately from an independently stated invariant. Include a known failing synthetic case to demonstrate that the assertion can detect an incorrect result.

**Evidence.** [Pytest pinned source](https://github.com/pytest-dev/pytest/blob/26a3e489cd504a7302540d0fd929fa91c54b0b20/doc/en/how-to/parametrize.rst). Custom generation and explicit input/expected parameter sets illustrate separating case production from assertions. Source mechanism inspected; target execution and README adoption remain unverified.
