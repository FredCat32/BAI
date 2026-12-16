# Berks commercial / restaurant lead radar

Finds **early** public signals for restaurant and commercial kitchen build-outs in Berks County (useful for fabricators, TI trades, etc.).

## Run

```bash
cd lead-radar
python3 radar.py --days 14 --out out/radar-14d
```

Outputs:
- `out/radar-14d.json` — machine-readable
- `out/radar-14d.md` — ranked report (early / watch / late)

## Sources

1. **BerksConnect** new openings & construction (Ag inspections + planning)
2. **Berks County Eats** coming soon / recently opened
3. **PA DOS** open data (Berks entity filings) — monthly lag

## Scoring

| Score | Stage | Meaning |
| --- | --- | --- |
| 70+ | early | Demolition, remodel, registration-to-address, fit-out — act |
| 40–69 | watch | Noisy or mid signals |
| <40 | late | Opening inspection / now open — usually too late for counters |

## Limits

- Berks has no countywide building-permit API; municipal portals are next to wire.
- PA DOS extract often lags ~1 month.
- BerksConnect may rate-limit; radar falls back to `cache/`.
