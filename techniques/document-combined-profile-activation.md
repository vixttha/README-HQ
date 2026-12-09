<!-- catalog
{
  "title": "Document combined profile activation",
  "summary": "Show the required profile combination and the services it is intended to activate.",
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
  "use_when": "A supported development workflow needs multiple optional service groups."
}
-->

# Document combined profile activation

**Use when.** A supported development workflow needs multiple optional service groups.

**Problem.** Readers enable only one group and miss another dependency.

**Practice.** Show the required profile combination and the services it is intended to activate.

**Example (illustrative).** A diagnostic session needs both metrics and debug profiles.

**Limits.** Use the actual Compose version, profile configuration and test project. Targeting one optional service is not necessarily equivalent to activating its full profile; inspect the running set. The example is illustrative, not an executed result.

**Result to check.** List the active services and verify the documented diagnostic route.

**Evidence.** [Primary research lead](https://docs.docker.com/compose/how-tos/profiles). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
