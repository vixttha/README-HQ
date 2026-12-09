<!-- catalog
{
  "title": "Document audit log actor identity scope",
  "summary": "Explain how actor identity is represented and distinguish delegated or system actions when supported.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "security-logging",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "An audit record names an actor that may be a service or person."
}
-->

# Document audit log actor identity scope

**Use when.** An audit record names an actor that may be a service or person.

**Problem.** An ambiguous actor identifier can make a service action appear to have been performed directly by a human user.

**Practice.** Explain how actor identity is represented and distinguish delegated or system actions when supported.

**Example (illustrative).** An automated job records its service identity instead of attributing the action to an unrelated user.

**Limits.** Do not publish actual account identifiers or assume every logger exposes both initiating and effective identities. The example is illustrative, not an executed result.

**Result to check.** Use a synthetic person, service identity and supported delegated action. Compare the documented actor fields against the actual emitted records and flag ambiguous identity scope.

**Evidence.** [OWASP pinned source](https://github.com/OWASP/CheatSheetSeries/blob/48077f69f5a2b5d623a8720aeb39a7ad95b03aa1/cheatsheets/Logging_Cheat_Sheet.md#event-attributes). Actor identity can describe a human or a machine; the event context is necessary to interpret it. Commit-pinned source; target execution and README adoption remain unverified.

**Source reconciliation (2026-12-08).** [Event attributes: actor](https://github.com/OWASP/CheatSheetSeries/blob/560f4909c65fd272ee04b6c4e4b4c0c94e87f108/cheatsheets/Logging_Cheat_Sheet.md#L153). Actor identity needs the actual representation and context; distinguish human, delegated and service actions where supported. This establishes source context only; the target check has not been executed.
