# Adopter documentation workspace

Start with a blank project-owned history. Create a separate working directory for each proposed documentation version and retain the owner-accepted bytes and associated assets.

Record the documentation version, target repository and exact commit, source evidence, selected technique IDs and their library revision, validation result and limitations, owner acceptance reference, and publication commit when applicable. Never invent approval or release status.

Suggested structure (illustrative):

```text
workspace/
  VERSION/
    DRAFT.md
    EVIDENCE.json
versions/
  VERSION/
    README.md
    CHANGELOG.md
```

Keep a local index of accepted versions and publication status. Preserve old records during upgrades. Project records are adopter-owned and are not part of the neutral distribution. The original archive validator and historical Graphify evidence stay upstream pending separate portable implementation and rights review.
