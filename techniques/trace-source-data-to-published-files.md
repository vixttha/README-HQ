<!-- catalog
{
  "title": "Show how source data becomes published files",
  "summary": "Map each output to inputs, processing script and relevant filtering or aggregation.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "datasets"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "Published files are derived from multiple source inputs."
}
-->

# Show how source data becomes published files

**Use when.** Published files are derived from multiple source inputs.

**Problem.** Published files are derived from multiple source inputs. Missing documentation makes the reader's interpretation or next action ambiguous.

**Practice.** Map each output to inputs, processing script and relevant filtering or aggregation.

**Example (illustrative).** Illustrative: raw CSV -> normalize.py -> processed.parquet.

**Limits.** Apply only where the stated condition holds. Do not claim evidence for untested environments, inaccessible inputs or unsupported variants.

**Result to check.** A reader can trace each output to its documented sources.

**Evidence.** Research leads, not a verified reader outcome: [Dryad data documentation](https://datadryad.org/help/guides/best_practices) · [DVC pipeline dependencies and outputs](https://doc.dvc.org/user-guide/pipelines/defining-pipelines)
