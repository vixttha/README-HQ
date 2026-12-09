<!-- catalog
{
  "title": "Document missing lock state failure interpretation",
  "summary": "Explain where valid lock state belongs and how maintainers repair it.",
  "tasks": [
    "handoff",
    "verification"
  ],
  "tags": [
    "gradle-dependencies",
    "research-expansion",
    "expansion-v014"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A build requires existing lock state for selected configurations."
}
-->

# Document missing lock state failure interpretation

**Use when.** A build requires existing lock state for selected configurations.

**Problem.** A fresh contributor cannot distinguish missing lock state from dependency download failure.

**Practice.** Explain where valid lock state belongs and how maintainers repair it.

**Example (illustrative).** A newly added locked configuration needs an intentional lock generation step.

**Limits.** Inspect lock coverage and resolved configurations for the actual build. Refresh locks only during an intentional dependency change; ordinary builds should not silently change the dependency contract. The example is illustrative, not an executed result.

**Result to check.** Run the affected resolution with committed lock state.

**Evidence.** [Primary research lead](https://docs.gradle.org/current/userguide/dependency_locking.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
