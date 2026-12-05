# /criterio-treasury:collections-check 

Términos vigentes (versión 1.6); periodo tomado de la fecha de corte del reporte: 2026-09. Hay dos señales para atender: un cliente sobre su cupo y una gestión de cobro fuera del horario.

# Recaudo y cartera · Almacenes Caribe · periodo 2026-09

**Entidad:** Almacenes Caribe (900765432) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Áurea, versión 1.9.0 · **Aprueba:** Sofía León · **Comando:** `collections-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un cliente debe más que su cupo aprobado (`customer_over_limit`) | 37001 debe 680.000,00 y su cupo es 340.000,00 | 340.000,00 | — | — | `2026-09/60-tesoreria/recaudo/cartera.csv` fila 2 · `00-referencia/politica-tesoreria.csv` fila 8 |
| 2 | Una gestión de cobro se hizo fuera del horario de la política (`contact_outside_hours`) | la gestión a 37002 del 2026-09-08 a las 20:15 está fuera del horario de la política (7 a 19 h) | — | — | — | `2026-09/60-tesoreria/recaudo/gestiones.csv` fila 4 · `00-referencia/politica-tesoreria.csv` fila 12 |

## El resultado

**Recaudo:** 4 pagos por 2.440.000,00 · aplicado 2.440.000,00 · sin aplicar 0 · aplicados de más 0 · a otro tercero 0

**Cartera:** 3 documentos de 3 clientes por 1.480.000,00

| Al día | 1–30 | 31–60 | 61–90 | Más de 90 |
|---|---|---|---|---|
| 320.000,00 | 680.000,00 | 480.000,00 | 0,00 | 0,00 |

**Gestión de cobranza:** 3 gestiones · fuera de horario 1 · semanas sobre el límite 0 · promesas incumplidas 0

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-referencia/politica-tesoreria.csv`
- `2026-09/60-tesoreria/recaudo/cartera.csv`
- `2026-09/60-tesoreria/recaudo/gestiones.csv`

Corrida registrada como `2026-10-06-collections-check-1`.