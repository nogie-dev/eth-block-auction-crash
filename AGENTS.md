# Worker rules (all agents in this repo)

- Read `docs/brief.md`, `docs/decisions.md`, and your contract in `contracts/` before working.
- Write only inside your contract's allowed paths. `prior-2025-1010/` is read-only evidence.
- Every number you report must come from a script output or a cited source file in this repo.
  Label created/estimated vs observed. Never present a relay-observed subset as the full auction.
- Record data provenance (source URL/API, query, fetch time UTC, row count, sha256) in
  `data/provenance.md` for anything you download.
- Do not commit secrets, API keys, or session tokens. Public data only unless the contract says otherwise.
- Verify before reporting: re-run your script/checks and paste the command + result summary.
- Commit in small units on your assigned branch; do not merge to `main` yourself.
- If a definition is ambiguous (liquidation-related tx, proposer payment, competition metric),
  stop and write the ambiguity into your report instead of silently choosing.
