<!-- catalog
{
  "title": "Distinguish localized UI labels from stable configuration keys",
  "summary": "Name the stable machine-facing key separately from its actual localized label.",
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
  "use_when": "A reader changes settings through translated controls."
}
-->

# Distinguish localized UI labels from stable configuration keys

**Use when.** A reader changes settings through translated controls.

**Problem.** A translated control label can be mistaken for the literal key required by a configuration parser.

**Practice.** Name the stable machine-facing key separately from its actual localized label.

**Example (illustrative).** A translated display name maps to one unchanged configuration identifier.

**Limits.** Do not translate literal commands or keys. Avoid claiming stability across releases without a documented compatibility contract. The example is illustrative, not an executed result.

**Result to check.** Inspect the actual schema and two supported UI translations. Change the same synthetic setting through each interface and compare the stored configuration key and effective value.

**Evidence.** [Internationalization reference](https://www.w3.org/TR/2024/DNOTE-i18n-glossary-20240118/). Non-linguistic internal identifiers differ from natural-language fields; a stable key is a product-specific contract. Dated or edition-specific reference inspected; target execution and README adoption remain unverified.
