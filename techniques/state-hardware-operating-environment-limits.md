<!-- catalog
{
  "title": "State hardware operating environment limits",
  "summary": "Link the manufacturer's temperature and environmental limits relevant to the project and distinguish tested conditions.",
  "tasks": [
    "overview"
  ],
  "tags": [
    "electronics",
    "research-expansion",
    "hardware"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A physical device has specified environmental limits."
}
-->

# State hardware operating environment limits

**Use when.** A physical device has specified environmental limits.

**Problem.** A prototype tested in one environment may fail or become unsafe outside its documented temperature, humidity or operating limits.

**Practice.** Link the manufacturer's temperature and environmental limits relevant to the project and distinguish tested conditions.

**Example (illustrative).** A prototype is documented for indoor conditions, not automatically outdoor operation.

**Limits.** Confirm manufacturer specifications and the exact hardware revision before using a wiring or measurement example. Do not infer electrical limits from connector shape or software names; use qualified review for unsafe or uncertain circuits. The illustrative example is not an executed result.

**Result to check.** Compare claimed environment with component specifications and actual tests.

**Evidence.** [Primary research lead](https://docs.arduino.cc/tutorials/uno-q/power-specification/). Proposed documentation adaptation, not an independently executed target check.
