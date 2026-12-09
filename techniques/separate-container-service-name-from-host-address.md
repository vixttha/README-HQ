<!-- catalog
{
  "title": "Separate container service name from host address",
  "summary": "Give a host-side address and a service-to-service address as separate examples.",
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
  "use_when": "A Compose stack publishes service ports."
}
-->

# Separate container service name from host address

**Use when.** A Compose stack publishes service ports.

**Problem.** Readers use localhost inside a container to reach another service.

**Practice.** Give a host-side address and a service-to-service address as separate examples.

**Example (illustrative).** The host uses localhost:8080; the web container reaches api:8080.

**Limits.** Check actual service names, networks and port bindings from the relevant connection origin. A reachable host port does not prove container-to-container reachability; avoid exposing a live service. The example is illustrative, not an executed result.

**Result to check.** Test connectivity from both named locations.

**Evidence.** [Primary research lead](https://docs.docker.com/compose/how-tos/networking/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
