# DatosClaros — skill para agentes

## Cuándo
- El usuario entrega un CSV y quiere saber qué contiene o si está sano.
- Antes de limpiar, analizar o importar datos de un cliente.

## Cómo
1. Ejecutá: `PYTHONPATH=src python3 -m datosclaros datos.csv`
2. Reportá filas, tipos, nulos, duplicados y outliers tal cual salen.
3. No corrijas datos sin que el usuario lo pida; esto solo perfila.

Sin nube, sin claves, sin enviar datos fuera de la máquina.
