<!-- catalog
{
  "title": "Memory Continuity Handoff",
  "summary": "Resume work with the right archived context and persistent state.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "reader-design",
    "continuity"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "steps": [
    "turn-an-archived-readme-into-a-handoff",
    "snapshot-source-identity",
    "save-or-persistence-checkpoint",
    "agent-instruction-pointer"
  ]
}
-->

# Memory Continuity Handoff

**Reader task.** Resume work with the right archived context and persistent state.

**Use when.** Resume work with the right archived context and persistent state. The target project has the relevant real capabilities or documentation needs.

| Technique | Contribution |
| --- | --- |
| [Turn an archived README into a handoff](../techniques/turn-an-archived-readme-into-a-handoff.md) | Put the maintained successor and new project name, if any, at the top of the archive. |
| [Snapshot source identity](../techniques/snapshot-source-identity.md) | Record the origin and digest of frozen README or asset bytes when exact archival identity matters. |
| [Save or persistence checkpoint](../techniques/save-or-persistence-checkpoint.md) | Tell readers what should survive a restart and how to confirm it. |
| [Link authoritative agent instructions](../techniques/agent-instruction-pointer.md) | Point an agent to the repository’s applicable instructions from the README. |

**Adaptation.** Read each selected technique; omit inapplicable practices rather than inventing features or imposing additional process. Place deeper detail in linked guides when appropriate.

**Result to check.** Resume work with the right archived context and persistent state. Verify the selected route against the target revision and distinguish observed outcomes from unchecked claims.

**Evidence.** Adapted from owner-supplied RepoTracelith documentation design C45; exact technique IDs reconciled against the original 144-technique catalog and this library baseline. Composition proposal, not a verified reader outcome.
