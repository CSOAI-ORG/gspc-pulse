# Reconciliation — measured the measurer

_Where two independent runners read the same field on the same day and
_disagreed, plus standing framing/live divergences. Disagreement is the
_finding: shown, never silently reconciled. Measurement, not endorsement._

- Disputed field-days: **22**
- `2026-11-03` — cards_store = 335 (manual-reproduction); cards_store = 336 (canonical, gspc-live-zcode)
- `2026-11-04` — cards_store = 335 (manual-reproduction); cards_store = 336 (gspc-live-zcode, gspc-live@0.3.4, gspc-live@0.5.0)
- `2026-11-07` — cards_store = 335 (manual-reproduction); cards_store = 336 (gspc-live-zcode)
- `2026-11-09` — kev_count = 1769 (m4-node); kev_count = 1773 (m4-node)
- `2026-11-13` — kev_count = 1779 (github-actions); kev_count = 1781 (github-actions)
- `2026-11-13` — root_card_count = 442 (github-actions); root_card_count = 452 (github-actions); root_card_count = 458 (github-actions)
- `2026-11-14` — root_card_count = 452 (github-actions); root_card_count = 453 (github-actions)
- `2026-11-15` — root_card_count = 453 (github-actions); root_card_count = 454 (github-actions)
- `2026-11-20` — cards_store = 335 (github-actions); cards_store = 336 (gspc-live-zcode)
- `2026-11-20` — kev_count = 1786 (github-actions, gspc-live-zcode); kev_count = 1790 (github-actions)
- `2026-11-20` — root_card_count = 452 (github-actions); root_card_count = 453 (github-actions, gspc-live-zcode)
- `2026-11-21` — cards_store = 335 (github-actions); cards_store = 336 (gspc-live-zcode)
- `2026-11-21` — root_card_count = 451 (github-actions, gspc-live-zcode); root_card_count = 453 (github-actions, gspc-live-zcode)
- `2026-11-22` — cards_store = 335 (github-actions); cards_store = 336 (gspc-live-zcode)
- `2026-11-22` — root_card_count = 452 (github-actions, gspc-live-zcode); root_card_count = 453 (github-actions, gspc-live-zcode)
- `2026-11-23` — cards_store = 335 (github-actions); cards_store = 336 (gspc-live-zcode)
- `2026-11-24` — capsules_total = 10629 (github-actions); capsules_total = 11529 (github-actions)
- `2026-11-24` — kev_count = 1792 (github-actions); kev_count = 1795 (github-actions)
- `2026-12-10` — kev_count = 1821 (github-actions); kev_count = 1824 (github-actions)
- `2026-12-17` — kev_count = 1850 (github-actions); kev_count = 1853 (github-actions)
- `2026-12-22` — kev_count = 1861 (github-actions); kev_count = 1863 (github-actions)
- `2026-12-29` — kev_count = 1870 (github-actions); kev_count = 1874 (github-actions)

## Known standing divergences (two/three labelled numbers)

- Signed card **index declares 335**; **/api/cards count endpoint
  reports 336** (includes the separate-schema cross-border East-West
  card); **/api/state card_chain.bodies_verified_valid reads 335**.
  Three surfaces, three labelled numbers, all honest.
- The head card's **frozen framing says “13 measured of 14
  quotable”**; the live count is **34/34**. Cards cannot be
  re-signed — the live count comes from GET /api/gspc, never from
  inside a card.

## Public-root verification (independent, full recompute)

- Latest: **VALID** at `2027-01-02T06:03:03Z` · {"leaves": 452, "levels": 9, "published": "bc4d3395054bad8ddc2b90d28d376f8b0e5200af05080b5d8affdfe566020672", "recomputed": "bc4d3395054bad8ddc2b90d28d376f8b0e5200af05080b5d8affdfe
