![demo](assets/demo.gif)

# ara1730 · Basketball Shot Chart

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![logo](assets/logo.svg)

> Cada zona conta a verdade sobre sua dieta de arremessos.

Rastreador local de shot chart: % de arremessos, eFG%, pontos por arremesso e dieta por zona da quadra.

## O que faz

- FG%, eFG% e pontos por arremesso no aro, garrafão, média distância, corner e arco de três, além de lances livres
- Zonas mais quente e mais fria com participação de cada zona
- Avisos honestos de amostra pequena em vez de precisão falsa

- Trilingual interface (EN / PT / ES) with a visible selector, saved preference and English by default.
- Dark premium dashboard — court heat zones — accent `#4ade80`.
- Python, standard library only, zero dependencies, fully offline.

## Exemplo real da demo

Entrada de exemplo (`exemplo/arremessos.json`):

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

Saída da demo (offline, dados fictícios fixos):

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

## Print da interface

![print](assets/print.png)

## Gráfico

![grafico](assets/grafico.svg)

## Como rodar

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

## Testes

```sh
make check
```

Os testes trilíngues verificam que os dicionários EN/PT/ES têm as mesmas chaves, que o seletor de idioma persiste em localStorage e que os três READMEs se linkam. O `make check` também confere o gráfico determinístico com diff.

## Privacidade

Tudo roda na sua máquina. O servidor escuta só em `127.0.0.1:17300`, usa apenas a biblioteca padrão, tem zero dependências, sem conta, sem nuvem e sem telemetria. Seus dados nunca saem do computador.

## Limites honestos

É um apoio de planejamento, não é orientação médica nem substitui treinador qualificado, arbitragem ou regras oficiais de competição. As estimativas são heurísticas simples e transparentes a partir dos números informados; amostras pequenas são sinalizadas em vez de disfarçadas de precisão. Pare e procure cuidado profissional se sentir dor.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).
