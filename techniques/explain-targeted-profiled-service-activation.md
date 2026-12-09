<!-- catalog
{
  "title": "Explain targeted profiled service activation",
  "summary": "Distinguish explicitly targeting a service from enabling its full profile.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "compose-profiles",
    "research-expansion",
    "expansion-v014",
    "docker",
    "container"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A reader starts an optional service by name."
}
-->

# Explain targeted profiled service activation

**Use when.** A reader starts an optional service by name.

**Problem.** They expect every other service in its profile to start too.

**Practice.** Distinguish explicitly targeting a service from enabling its full profile.

**Example (illustrative).** Starting a one-off admin service does not imply launching all debug tools.

**Limits.** Use the actual Compose version, profile configuration and test project. Targeting one optional service is not necessarily equivalent to activating its full profile; inspect the running set. The example is illustrative, not an executed result.

**Result to check.** Inspect the resulting service set in a disposable stack.

**Evidence.** [Primary research lead](https://docs.docker.com/compose/how-tos/profiles). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
