<!-- catalog
{
  "title": "Explain mixed-direction identifier display",
  "summary": "Keep code and identifiers legible and distinguish their visual ordering from surrounding prose.",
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
  "use_when": "A localized document embeds identifiers from another writing direction."
}
-->

# Explain mixed-direction identifier display

**Use when.** A localized document embeds identifiers from another writing direction.

**Problem.** A command or identifier embedded in RTL prose may appear in a misleading visual order even though its stored characters are unchanged.

**Practice.** Keep code and identifiers legible and distinguish their visual ordering from surrounding prose.

**Example (illustrative).** A right-to-left example includes a separately isolated left-to-right file identifier.

**Limits.** Do not reverse stored text or insert unreviewed invisible characters into executable code. Use display-level isolation where the renderer supports it. The example is illustrative, not an executed result.

**Result to check.** Render a synthetic mixed-direction sentence with an identifier using the target's supported isolation mechanism. Compare visual placement and copied identifier code points with the original fixture.

**Evidence.** [Internationalization reference](https://www.w3.org/TR/string-meta/). Direction metadata and isolation support presentation of mixed-direction strings while preserving their logical content. Live reference inspected; target execution and README adoption remain unverified.
