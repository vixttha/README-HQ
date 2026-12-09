<!-- catalog
{
  "title": "Separate date-only and instant representations",
  "summary": "Explain whether a field is a calendar date or an instant with a time basis.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "internationalization",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A product handles calendar dates and timestamped events."
}
-->

# Separate date-only and instant representations

**Use when.** A product handles calendar dates and timestamped events.

**Problem.** Converting a date-only field to an instant can shift the apparent date when displayed in another zone.

**Practice.** Explain whether a field is a calendar date or an instant with a time basis.

**Example (illustrative).** A due date has no time-of-day meaning while a recorded event has an explicit time basis.

**Limits.** Do not infer midnight UTC from a date-only value unless that conversion is part of the actual contract. Identify calendar, precision and time basis. The example is illustrative, not an executed result.

**Result to check.** Store a synthetic date-only value and a separate explicit instant; display them in two supported zones. Verify the date-only field retains its calendar meaning while the instant changes its local presentation.

**Evidence.** [Internationalization reference](https://www.w3.org/TR/2024/DNOTE-i18n-glossary-20240118/). Calendar-field values and instants have different semantics; floating values are not fixed to one instant. Dated or edition-specific reference inspected; target execution and README adoption remain unverified.
