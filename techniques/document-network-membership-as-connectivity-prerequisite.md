<!-- catalog
{
  "title": "Document network membership as connectivity prerequisite",
  "summary": "Map communicating services to their common network and identify intentionally isolated services.",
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
  "use_when": "Services use separate custom networks."
}
-->

# Document network membership as connectivity prerequisite

**Use when.** Services use separate custom networks.

**Problem.** A shared project name is mistaken for permission to communicate.

**Practice.** Map communicating services to their common network and identify intentionally isolated services.

**Example (illustrative).** Only the API joins both frontend and backend networks.

**Limits.** Check actual service names, networks and port bindings from the relevant connection origin. A reachable host port does not prove container-to-container reachability; avoid exposing a live service. The example is illustrative, not an executed result.

**Result to check.** Inspect membership and test the permitted connection.

**Evidence.** [Primary research lead](https://docs.docker.com/compose/how-tos/networking/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
