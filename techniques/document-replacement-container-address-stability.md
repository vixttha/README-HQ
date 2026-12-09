<!-- catalog
{
  "title": "Document replacement container address stability",
  "summary": "Use the stable service name and describe reconnection expectations.",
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
  "use_when": "A Compose service may be recreated during an update."
}
-->

# Document replacement container address stability

**Use when.** A Compose service may be recreated during an update.

**Problem.** Consumers pin a changing container IP address.

**Practice.** Use the stable service name and describe reconnection expectations.

**Example (illustrative).** A client reconnects using the api service name after replacement.

**Limits.** Check actual service names, networks and port bindings from the relevant connection origin. A reachable host port does not prove container-to-container reachability; avoid exposing a live service. The example is illustrative, not an executed result.

**Result to check.** Recreate a disposable service and verify name-based reconnection.

**Evidence.** [Primary research lead](https://docs.docker.com/compose/how-tos/networking/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
