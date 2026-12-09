<!-- catalog
{
  "title": "Map each claim to the check that can reproduce it",
  "summary": "Pair the claim or reported result with its command, expected outcome, and the data it produces.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "verification"
  ],
  "aliases": [
    "claim to reproduction evidence"
  ],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A release, paper, or benchmark makes several separately checkable claims."
}
-->

# Map each claim to the check that can reproduce it

**Use when.** A release, paper, or benchmark makes several separately checkable claims.

**Reader task.** Verification and trust.

**Problem.** A single test summary can obscure which claims were independently exercised and which were only described.

**Practice.** Pair the claim or reported result with its command, expected outcome, and the data it produces. Label claims that fall outside the reproduction instructions.

**Example (illustrative).** For Figure 2, list the plotting command, output filename, and settings used.

**Limits.** Link each actual claim to its corresponding method and revision. Preserve failed or unavailable checks; a nearby passing test is not proof of an unrelated claim.

**Result to check.** A reader can produce the specified result and relate it to the exact claim.

**Evidence.** Research reference. Run the reader check on the target project before relying on the documented outcome.

**Research references.** [SPIN reproduction guidance](https://spin-web.github.io/SPIN2026/artifacts) · [USENIX artifact appendix guidance](https://www.usenix.org/conference/usenixsecurity22/artifact-appendix-guidelines)
