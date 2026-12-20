# DatosClaros

**ES** — Perfil de un CSV en una página: tipos, nulos, duplicados, rangos, media y outliers, con números europeos. Antes de analizar o entregar datos, sabé qué hay adentro.
Sin nube, sin claves, sin dependencias: Python 3 stdlib, todo local.

**EN** — One-page CSV profile: types, nulls, duplicates, ranges, mean and outliers, European numbers included. Know what is inside before analysing or delivering data.
No cloud, no API keys, no dependencies: Python 3 stdlib, fully local.

**IT** — Profilo di un CSV in una pagina: tipi, nulli, duplicati, intervalli, media e outlier, numeri europei inclusi. Sappi cosa contiene prima di analizzare o consegnare i dati.
Nessun cloud, nessuna chiave, nessuna dipendenza: Python 3 stdlib, tutto in locale.

## Uso / Usage / Uso

```bash
pip install .
datos-claros examples/ventas.csv
datos-claros datos.csv --json
# sin instalar:
PYTHONPATH=src python3 -m datosclaros examples/ventas.csv
```

## Ejemplo / Example / Esempio

```text
# Perfil del CSV
- Filas: 3  - Columnas: 4  - Filas duplicadas: 0
- **precio** (numero): nulos 0, únicos 3, rango 1.5–1234.56, media 415.35
- **nota** (texto): nulos 1, únicos 1, más común: ok
```

Tests: `python3 -m unittest discover -s tests`.

## Límites honestos / Honest limits / Limiti onesti

Determinista y simple: infiere tipos por contenido, outliers por IQR. No limpia ni corrige: muestra, vos decidís.

Creado con ARTGA, el sistema multiagente de Gaston, dirigido por Muse.
Licencia MIT.
