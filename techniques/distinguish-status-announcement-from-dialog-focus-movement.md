<!-- catalog
{
  "title": "Distinguish status announcement from dialog focus movement",
  "summary": "Document whether feedback preserves focus or opens an interactive dialog.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "wcag-status",
    "research-expansion",
    "expansion-v018",
    "accessibility",
    "a11y"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "An interface provides nonblocking progress feedback."
}
-->

# Distinguish status announcement from dialog focus movement

**Use when.** An interface provides nonblocking progress feedback.

**Problem.** Readers expect focus to jump to every update.

**Practice.** Document whether feedback preserves focus or opens an interactive dialog.

**Example (illustrative).** A save status is announced while focus stays on its button.

**Limits.** Test supported assistive technology and actual focus behavior. A visual status message or accessible-name inspection alone does not prove that an announcement is delivered. The example is illustrative, not an executed result.

**Result to check.** In the supported rendered fixture, trigger a synthetic status update with keyboard focus on a known control; verify the focus stays where intended and independently inspect the assistive-technology announcement. Repeat for a separately documented interactive dialog.

**Evidence.** [WCAG 2.2 dated recommendation — status messages](https://www.w3.org/TR/2023/REC-WCAG22-20231005/#status-messages). Status messages within the criterion's scope must be programmatically determinable without receiving focus. Dated recommendation; target execution and README adoption remain unverified.

**Related technique.** [explain a focus transition after an action](explain-a-focus-transition-after-an-action.md). A nonblocking status announcement can be exposed without moving focus; the linked focus technique concerns the next active region after an actual transition.
