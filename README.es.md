![demo](assets/demo.gif)

# ara1730 · Basketball Shot Chart

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![logo](assets/logo.svg)

> Cada zona dice la verdad sobre tu dieta de tiros.

Rastreador local de shot chart: % de tiros, eFG%, puntos por tiro y dieta por zona de la cancha.

## Qué hace

- FG%, eFG% y puntos por tiro en aro, pintura, media distancia, esquina y arco de tres, además de tiros libres
- Zonas más caliente y más fría con participación por zona
- Avisos honestos de muestra pequeña en vez de precisión falsa

- Trilingual interface (EN / PT / ES) with a visible selector, saved preference and English by default.
- Dark premium dashboard — court heat zones — accent `#4ade80`.
- Python, standard library only, zero dependencies, fully offline.

## Ejemplo real de la demo

Entrada de ejemplo (`exemplo/arremessos.json`):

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

Salida de la demo (sin conexión, datos ficticios fijos):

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

## Captura de la interfaz

![print](assets/print.png)

## Gráfico

![grafico](assets/grafico.svg)

## Cómo ejecutarlo

```sh
./bin/ara1730 demo
./bin/ara1730 chart exemplo/arremessos.json
./bin/ara1730 grafico assets/grafico.svg
./bin/ara1730 serve   # http://127.0.0.1:17300
```

## API local

| Route | Description |
|---|---|
| `GET /` | Trilingual web interface |
| `GET /api/health` | `{"ok":true,"agente":"ara1730","porta":17300}` |
| `GET /api/demo` | Deterministic offline demo result |
| `POST /api/chart` | Main analysis, JSON in / JSON out |

## Pruebas

```sh
make check
```

Las pruebas trilingües verifican que los diccionarios EN/PT/ES comparten las mismas claves, que el selector de idioma persiste en localStorage y que los tres README se enlazan. `make check` también compara el gráfico determinista con diff.

## Privacidad

Todo se ejecuta en tu máquina. El servidor escucha solo en `127.0.0.1:17300`, usa solo la biblioteca estándar, tiene cero dependencias, sin cuenta, sin nube y sin telemetría. Tus datos nunca salen de la computadora.

## Límites honestos

Es un apoyo de planificación, no es consejo médico ni sustituye a un entrenador cualificado, al arbitraje o a las reglas oficiales de competición. Las estimaciones son heurísticas simples y transparentes desde los números ingresados; las muestras pequeñas se señalan en vez de disfrazarse de precisión. Detente y busca atención profesional si sientes dolor.

## Licencia

MIT © 2026 allyxzs. Ver [LICENSE](LICENSE).
