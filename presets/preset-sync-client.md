<!-- catalog
{
  "title": "Synchronization client strategy",
  "summary": "A client that discovers and synchronizes changing external resources under bounded permissions.",
  "tasks": [
    "overview",
    "verification",
    "handoff"
  ],
  "tags": [
    "sync"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "steps": [
    "reader-read-only-vs-writable-hosts",
    "reader-freshness-and-coverage",
    "reader-concurrent-writing-and-recovery",
    "reader-identity-continuity",
    "reader-mechanical-interface-contract",
    "reader-claim-to-proof-map"
  ],
  "use_when": "A client that discovers and synchronizes changing external resources under bounded permissions."
}
-->

# Synchronization client strategy

**Use when.** A client that discovers and synchronizes changing external resources under bounded permissions.

**Reader task.** Select a coherent strategy and apply only practices relevant to the target.

- [Read-Only vs. Writable Hosts](../combinations/reader-read-only-vs-writable-hosts.md)
- [Freshness and Coverage Boundaries](../combinations/reader-freshness-and-coverage.md)
- [Concurrent Writing and Recovery](../combinations/reader-concurrent-writing-and-recovery.md)
- [Persistent Identity and Workspace Continuity](../combinations/reader-identity-continuity.md)
- [Mechanical Interface Contract](../combinations/reader-mechanical-interface-contract.md)
- [Claim-to-Proof Map](../combinations/reader-claim-to-proof-map.md)

**Adaptation.** Resolve the preset into ordered unique techniques. Keep product and supporting guides independent. For private projects, use public-safe fictional examples and do not expose credentials, private inventory or unpublished records. Do not claim that every technique must appear on the homepage.

**Result to check.** A reader can locate the relevant task, complete the actual supported first action and interpret its evidence and limitations.

**Evidence.** Proposed strategy; no target execution. 
