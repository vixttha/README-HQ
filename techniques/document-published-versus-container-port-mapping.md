<!-- catalog
{
  "title": "Document published versus container port mapping",
  "summary": "Label both sides of the mapping and where each is used.",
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
  "use_when": "A service listens on a different internal port from its host binding."
}
-->

# Document published versus container port mapping

**Use when.** A service listens on a different internal port from its host binding.

**Problem.** A reader passes the host port to another container.

**Practice.** Label both sides of the mapping and where each is used.

**Example (illustrative).** A host binding of 8080 maps to port 80 in the container.

**Limits.** Check actual service names, networks and port bindings from the relevant connection origin. A reachable host port does not prove container-to-container reachability; avoid exposing a live service. The example is illustrative, not an executed result.

**Result to check.** Inspect the mapping and connect from the intended location.

**Evidence.** [Primary research lead](https://docs.docker.com/compose/how-tos/networking/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
