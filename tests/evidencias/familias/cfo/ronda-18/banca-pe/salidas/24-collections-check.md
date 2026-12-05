# /criterio-treasury:collections-check 

Términos vigentes (versión 1.6, ya aceptada). Periodo revisado: 2026-09. Hay una señal por atender: un deudor con más gestiones por semana de las que permite la política.

# Recaudo y cartera · Banco Ribera · periodo 2026-09

**Entidad:** Banco Ribera (20710000019) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Áurea, versión 1.9.0 · **Aprueba:** Sofía León · **Comando:** `collections-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un deudor recibió más gestiones en una semana de las que permite la política (`contact_too_frequent`) | 71002 recibió 3 gestiones en la semana 38 de 2026 y la política permite 2 | — | — | — | `2026-09/60-tesoreria/recaudo/gestiones.csv` filas 4, 5 y 6 · `00-referencia/politica-tesoreria.csv` fila 14 |

## El resultado

**Recaudo:** 4 pagos por 12,200.00 · aplicado 12,200.00 · sin aplicar 0 · aplicados de más 0 · a otro tercero 0

**Cartera:** 3 documentos de 3 clientes por 7,400.00

| Al día | 1–30 | 31–60 | 61–90 | Más de 90 |
|---|---|---|---|---|
| 1,600.00 | 3,400.00 | 2,400.00 | 0.00 | 0.00 |

**Gestión de cobranza:** 5 gestiones · fuera de horario 0 · semanas sobre el límite 1 · promesas incumplidas 0

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-referencia/politica-tesoreria.csv`
- `2026-09/60-tesoreria/recaudo/gestiones.csv`

La corrida quedó registrada como `2026-10-06-collections-check-1`. Lo que ve arriba está guardado en `estado-finanzas/20710000019-banco-ribera/corridas/salida-collections-check.md`.