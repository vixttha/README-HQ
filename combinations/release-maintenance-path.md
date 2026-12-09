<!-- catalog
{
  "title": "Supported release maintenance",
  "summary": "Find supported versions and the correct migration path.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "maintenance"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "steps": [
    "state-supported-release-lifetimes",
    "declare-public-interface-boundary",
    "upgrade-or-migration-route",
    "give-readers-an-upgrade-preflight",
    "give-a-deprecation-notice-a-replacement-and-timeline"
  ]
}
-->

# Supported release maintenance

**Reader task.** Find supported versions and the correct migration path.

**Use when.** The target has the corresponding maintenance workflow and real examples to document.

1. [state-supported-release-lifetimes](../techniques/state-supported-release-lifetimes.md)
2. [declare-public-interface-boundary](../techniques/declare-public-interface-boundary.md)
3. [upgrade-or-migration-route](../techniques/upgrade-or-migration-route.md)
4. [give-readers-an-upgrade-preflight](../techniques/give-readers-an-upgrade-preflight.md)
5. [give-a-deprecation-notice-a-replacement-and-timeline](../techniques/give-a-deprecation-notice-a-replacement-and-timeline.md)

**Result to check.** Find supported versions and the correct migration path. Verify the documented route on the actual target revision.

**Evidence.** Proposed composition of existing learning records; no combined execution claim.

**Limits.** Omit steps unsupported by the project; retain exact source and platform evidence for claims.
