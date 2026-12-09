<!-- catalog
{
  "title": "Document service port versus target port",
  "summary": "Label the exposed service port and backend target port separately.",
  "tasks": [
    "first-result"
  ],
  "tags": [
    "kubernetes-services",
    "research-expansion",
    "expansion-v014",
    "kubernetes",
    "k8s"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A Service exposes a port differing from its backend listener."
}
-->

# Document service port versus target port

**Use when.** A Service exposes a port differing from its backend listener.

**Problem.** Readers troubleshoot the wrong port.

**Practice.** Label the exposed service port and backend target port separately.

**Example (illustrative).** Service port 80 forwards to application port 8080.

**Limits.** Use a disposable cluster/namespace and verify connectivity from the stated origin. Service existence, selected endpoints and external reachability are separate outcomes. The example is illustrative, not an executed result.

**Result to check.** Inspect service configuration and test its documented endpoint.

**Evidence.** [Primary research lead](https://kubernetes.io/docs/concepts/services-networking/service/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
