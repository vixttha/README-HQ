<!-- catalog
{
  "title": "Document profile dependent service activation",
  "summary": "List which services start in the default route and which profile adds optional ones.",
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
  "use_when": "A Compose project has optional services controlled by profiles."
}
-->

# Document profile dependent service activation

**Use when.** A Compose project has optional services controlled by profiles.

**Problem.** Readers expect every defined service to launch by default.

**Practice.** List which services start in the default route and which profile adds optional ones.

**Example (illustrative).** The base stack omits a debug dashboard enabled by the debug profile.

**Limits.** Use the actual Compose version, profile configuration and test project. Targeting one optional service is not necessarily equivalent to activating its full profile; inspect the running set. The example is illustrative, not an executed result.

**Result to check.** Compare running services before and after activating the profile.

**Evidence.** [Primary research lead](https://docs.docker.com/compose/how-tos/profiles). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
