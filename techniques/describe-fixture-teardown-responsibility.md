<!-- catalog
{
  "title": "Describe fixture teardown responsibility",
  "summary": "Name the actual cleanup behavior and distinguish fixture resources from user-owned state.",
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
  "use_when": "A test allocates resources that must be released."
}
-->

# Describe fixture teardown responsibility

**Use when.** A test allocates resources that must be released.

**Problem.** A failed setup can leave allocated fixture resources behind or tempt a reader to delete unrelated user state.

**Practice.** Name the actual cleanup behavior and distinguish fixture resources from user-owned state.

**Example (illustrative).** A test fixture removes only its own temporary directory.

**Limits.** A yield fixture that fails before yielding does not run the code after yield. Register cleanup only for acquired resources and never exercise cleanup against user-owned files. The example is illustrative, not an executed result.

**Result to check.** Use a disposable fixture that records resource creation and cleanup. Exercise successful execution, failed assertion and a setup failure after one resource is acquired; compare the cleanup log and retained user-owned sentinel.

**Evidence.** [Pytest pinned source](https://github.com/pytest-dev/pytest/blob/26a3e489cd504a7302540d0fd929fa91c54b0b20/doc/en/how-to/fixtures.rst). Fixture finalization and safe teardown distinguish setup that completed from setup that failed. Source mechanism inspected; target execution and README adoption remain unverified.
