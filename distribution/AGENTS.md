# README HQ standalone candidate — agent entry

Read [README.md](README.md), [REUSE.md](REUSE.md) and [DISTRIBUTION.json](DISTRIBUTION.json). This review-only package is separate from product and archive branches. Use one agent in Head → Worker → Validate → Internal Auditor → Head order. Resolve source and target commits separately. Do not infer write, distribution or release authority. Use only authorized public GitHub-hosted runners for public checks. Keep private records private. Always use an explicit consumer repository with the reader; the inherited historical archive checks belong to the pinned upstream source; use `tools/check_archive.py` for adopter-owned frozen byte and inventory checks. Report actual checks and gaps. Do not overwrite adopter-owned records.

## Owner-approved engineering ecosystem laws

Read [ENGINEERING-LAWS.md](ENGINEERING-LAWS.md).

<!-- engineering-laws:start -->
1. **Independence:** Every tool must remain independently installable, usable, versioned and maintained.
2. **Composability:** Installing additional tools expands the agent's capabilities without creating mandatory dependencies.
3. **Portability:** No mandatory AI provider, model, agent harness or paid execution service.
4. **Persistence:** Project knowledge, decisions, progress and evidence survive the termination of an AI session.
5. **Verification:** Development claims must be supported by reproducible, revision-bound evidence.
6. **Owner authority:** The human retains control over scope, architectural decisions, integration and releases.
<!-- engineering-laws:end -->
