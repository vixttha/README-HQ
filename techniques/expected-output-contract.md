<!-- catalog
{
  "title": "Expected output contract",
  "summary": "Separate stable result fields from variable example values when exact comparison matters.",
  "tasks": [
    "first-result",
    "verification"
  ],
  "tags": [
    "success-checks"
  ],
  "aliases": [
    "expected command output"
  ],
  "evidence": "observed",
  "status": "active",
  "use_when": "A command or API produces output readers or scripts need to recognize."
}
-->

# Expected output contract

**Use when.** A command or API produces output readers or scripts need to recognize.

**Reader task.** First result and recovery.

**Problem.** Readers and scripts can mistake variable values for required output or miss a change to a stable field.

**Practice.** Name stable output fields, paths and status values, and explicitly identify generated values that vary. Put example output after the command; do not include it in copyable input.

**Example.** README HQ describes three expected receipt filenames and result states, and notes that commit IDs and absolute paths vary by run.

**Limits.** When values vary legitimately, compare invariants rather than copying a historical ID or path.

**Result to check.** A clean run matches every machine- or human-visible success cue.

**Evidence.** Observed in the [pinned receipt example](https://github.com/vixttha/README-HQ/blob/1f2bd364b698f9f144500a6be3dc937714105e41/README.md#recognize-your-first-result). The exact new virtual-environment walkthrough was not independently replayed.
