<!-- catalog
{
  "title": "Document language fallback order",
  "summary": "Explain the actual fallback selection and how readers recognize untranslated content.",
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
  "use_when": "A requested translation may not exist."
}
-->

# Document language fallback order

**Use when.** A requested translation may not exist.

**Problem.** A missing translation can silently substitute another language and lead the reader to the wrong localized instruction.

**Practice.** Explain the actual fallback selection and how readers recognize untranslated content.

**Example (illustrative).** A missing regional translation falls back to its supported base language when configured.

**Limits.** Do not assume every implementation uses RFC 4647 lookup. Distinguish language selection, missing individual message fallback and formatting locale. The example is illustrative, not an executed result.

**Result to check.** Create a synthetic translation fixture with one regional variant missing. Request that variant, record the selected language and repeat with an unsupported language; compare the result with the documented fallback sequence.

**Evidence.** [Internationalization reference](https://www.w3.org/TR/2026/NOTE-localizable-manifests-20261120/). Language-tag matching and lookup provide a defined selection approach; applications must identify their actual fallback rules. Dated or edition-specific reference inspected; target execution and README adoption remain unverified.
