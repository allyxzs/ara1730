![demo](assets/demo.gif)

# ara1730 · Basketball Shot Chart

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![logo](assets/logo.svg)

> Every zone tells the truth about your shot diet.

Local shot-chart tracker: field-goal %, eFG%, points per shot and shot diet by court zone.

## What it does

- FG%, eFG% and points per shot for rim, paint, midrange, corner and arc threes, plus free throws
- Best and coldest zones with shot-diet share per zone
- Honest small-sample warnings instead of fake precision

- Trilingual interface (EN / PT / ES) with a visible selector, saved preference and English by default.
- Dark premium dashboard — court heat zones — accent `#4ade80`.
- Python, standard library only, zero dependencies, fully offline.

## Real demo example

Example input (`exemplo/arremessos.json`):

```json
{
  "rimMade": 8,
  "rimAtt": 11,
  "paintMade": 5,
  "paintAtt": 9,
  "midMade": 4,
  "midAtt": 10,
  "cornerMade": 3,
  "cornerAtt": 5,
  "arcMade": 6,
  "arcAtt": 16,
  "ftMade": 7,
  "ftAtt": 9
}
```

Demo output (offline, fixed fictional data):

```text
{
  "effectiveFgPct": 59.8,
  "fieldGoalPct": 51.0,
  "trueShootingPct": 61.9,
  "totalPoints": 68,
  "fieldGoalAttempts": 51,
  "totalAttempts": 60,
  "pointsPerShot": 1.133,
  "bestZone": "Corner three",
  "coldestZone": "Midrange",
  "zones": [
    {
      "zone": "rim",
      "label": "Rim",
      "made": 8,
      "attempts": 11,
      "fgPct": 72.7,
      "pointsPerShot": 1.455,
      "points": 16,
      "dietSharePct": 18.3
    },
    {
      "zone": "paint",
      "label": "Paint (non-rim)",
      "made": 5,
      "attempts": 9,
      "fgPct": 55.6,
      "pointsPerShot": 1.111,
      "points": 10,
      "dietSharePct": 15.0
    },
    {
      "zone": "mid",
      "label": "Midrange",
      "made": 4,
      "attempts": 10,
      "fgPct": 40.0,
      "pointsPerShot": 0.8,
      "points": 8,
      "dietSharePct": 16.7
    },
    {
      "zone": "corner",
      "label": "Corner three",
      "made": 3,
      "attempts": 5,
      "fgPct": 60.0,
      "pointsPerShot": 1.8,
      "points": 9,
      "dietSharePct": 8.3
    },
    {
      "zone": "arc",
      "label": "Arc three",
      "made": 6,
      "attempts": 16,
      "fgPct": 37.5,
      "pointsPerShot": 1.125,
      "points": 18,
      "dietSharePct": 26.7
    },
    {
      "zone": "ft",
      "label": "Free throws",
      "made": 7,
      "attempts": 9,
      "fgPct": 77.8,
      "pointsPerShot": 0.778,
      "points": 7,
      "dietSharePct": 15.0
    }
  ],
  "warnings": [],
  "recommendations": [
    "Feed the corner three (1.8 pts/shot) until the defense adjusts.",
  …
```

## Screenshot

![print](assets/print.png)

## Chart

![grafico](assets/grafico.svg)

## Run it

```sh
./bin/ara1730 demo
./bin/ara1730 chart exemplo/arremessos.json
./bin/ara1730 grafico assets/grafico.svg
./bin/ara1730 serve   # http://127.0.0.1:17300
```

## Local API

| Route | Description |
|---|---|
| `GET /` | Trilingual web interface |
| `GET /api/health` | `{"ok":true,"agente":"ara1730","porta":17300}` |
| `GET /api/demo` | Deterministic offline demo result |
| `POST /api/chart` | Main analysis, JSON in / JSON out |

## Tests

```sh
make check
```

Trilingual checks verify the EN/PT/ES dictionaries share the same keys, the language selector persists in localStorage, and the three READMEs link to each other. `make check` also diffs the deterministic chart.

## Privacy

Everything runs on your machine. The server binds only to `127.0.0.1:17300`, uses only the standard library, has zero dependencies, no account, no cloud and no telemetry. Your inputs never leave the computer.

## Honest limits

This is a planning aid, not medical advice and not a substitute for a qualified coach, referee or official competition rules. Estimates are simple transparent heuristics from the numbers you enter; small samples are flagged instead of dressed up as precision. Stop and seek professional care if you feel pain.

## License

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
