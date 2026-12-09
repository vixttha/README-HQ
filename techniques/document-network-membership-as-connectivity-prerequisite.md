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

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Inspect membership and test the permitted connection.

**Evidence.** [Primary research lead](https://docs.docker.com/compose/how-tos/networking/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
