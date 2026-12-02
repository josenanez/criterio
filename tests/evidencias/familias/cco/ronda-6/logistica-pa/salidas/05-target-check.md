# /criterio-sales:target-check 

Los términos ya estaban vigentes (versión 1.6, aceptada en 1.6.0), así que no registré ninguna aceptación nueva. Corrí el reporte con `--today 2026-11-05`.

# La meta contra lo cerrado · Operadora Logística de Colón Sintética · periodo 2026-11

**Entidad:** Operadora Logística de Colón Sintética (155745678-2-2019) · **Fecha de corte:** 2026-11-03 · **Procesado:** 2026-11-05 · **Agente:** Augusto, versión 1.6.0 · **Comando:** `target-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Lo cerrado al corte se aparta de la meta del periodo, prorrateada por los días transcurridos, más del umbral (`target_vs_closed`) | 2026-11: cerrado 0.00 contra 132,300.00 esperado al corte (16.7 % del periodo de una meta de 793,800.00): -100 % | -132,300.00 | — | — | `00-referencia/metas.csv` fila 4 |

## El resultado

**Transcurrido del periodo:** 16.67 %

| Línea | Meta | Esperado al corte | Cerrado | Desviación |
|---|---|---|---|---|
| total | 793,800.00 | 132,300.00 | 0.00 | -100.00 % |

Por línea, nunca por persona. La meta la fija una persona.

## Lo que no se pudo procesar

- `20-comite/`: la ficha no trae el pronóstico comprometido de 2026-11: sin él no se compara

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-referencia/metas.csv`

Guardé la salida en `estado-comercial/155745678-2-2019-operadora-logistica-de-colon-sintetica/corridas/salida-target-check.md`. El motor registró la corrida como `2026-11-05-target-check-1`.

Copié el reporte del motor tal cual. No lo mostré con el encabezado y los textos añadidos por mí, porque no tenía más que decir.