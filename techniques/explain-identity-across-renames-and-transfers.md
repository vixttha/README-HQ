<!-- catalog
{
  "title": "Explain identity across renames and transfers",
  "summary": "Document the authoritative identity used to reconcile a renamed or moved object, how aliases are tracked and what happens when identity cannot be established. Distinguish new objects from moved ones.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "continuity"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A tool persists records whose source repository name or location can change."
}
-->

# Explain identity across renames and transfers

**Use when.** A tool persists records whose source repository name or location can change.

**Problem.** A tool persists records whose source repository name or location can change. Readers may otherwise misinterpret the actual state or scope.

**Practice.** Document the authoritative identity used to reconcile a renamed or moved object, how aliases are tracked and what happens when identity cannot be established. Distinguish new objects from moved ones.

**Example.** Illustrative: a renamed repository retains its observed provider identity; a different repository at its former path is not silently joined.

**Limits.** Apply only if the target implements the described behavior. Keep private data and credentials out of public examples.

**Result to check.** In an authorized fixture, verify the rename or transfer path and confirm an ambiguous identity is not silently merged.

**Evidence.** [GitHub repository transfer guidance](https://docs.github.com/en/repositories/creating-and-managing-repositories/transferring-a-repository) and [renaming guidance](https://docs.github.com/en/repositories/creating-and-managing-repositories/renaming-a-repository) describe redirects and exceptions; the README adaptation is proposed. No verified reader outcome.
