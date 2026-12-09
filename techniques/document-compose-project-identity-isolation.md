<!-- catalog
{
  "title": "Document compose project identity isolation",
  "summary": "State how a distinct project name scopes generated resources and which names are fixed.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "compose-networking",
    "research-expansion",
    "expansion-v014",
    "docker",
    "container"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "Two copies of a Compose application may run on one machine."
}
-->

# Document compose project identity isolation

**Use when.** Two copies of a Compose application may run on one machine.

**Problem.** Resource names or networks collide between trials.

**Practice.** State how a distinct project name scopes generated resources and which names are fixed.

**Example (illustrative).** Use separate project names for two disposable workspaces.

**Limits.** Check actual service names, networks and port bindings from the relevant connection origin. A reachable host port does not prove container-to-container reachability; avoid exposing a live service. The example is illustrative, not an executed result.

**Result to check.** Inspect both resource sets and check for unintended sharing.

**Evidence.** [Primary research lead](https://docs.docker.com/compose/how-tos/networking/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
