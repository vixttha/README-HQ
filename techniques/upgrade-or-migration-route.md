<!-- catalog
{
  "title": "Upgrade or migration route",
  "summary": "Name the starting version, intended destination, and relevant migration guide.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "maintenance"
  ],
  "aliases": [
    "upgrade path"
  ],
  "evidence": "unverified",
  "status": "active",
  "use_when": "Existing installations or saved files need a defined path to a later release."
}
-->

# Upgrade or migration route

**Use when.** Existing installations or saved files need a defined path to a later release.

**Reader task.** Quickstart and adoption.

**Problem.** A user with existing data may follow fresh-install instructions that omit migration prerequisites or state preservation.

**Practice.** Name the starting version, intended destination, and relevant migration guide.

**Example (illustrative).** Upgrade from the last supported version, run the migration, then check the project can open an existing file.

**Limits.** Name source and target versions, required intermediate steps and backup policy. Verify migration on a disposable copy; do not promise rollback unless supported.

**Result to check.** A test copy of old state reaches the new release and passes the documented check.

**Evidence.** Illustrative practice. Add a project example or test result when this technique is evaluated.
