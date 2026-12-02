# /criterio-sales:pipeline-check 

Términos vigentes (versión 1.6, aceptados por José Francisco Ñáñez para esta prueba). Este es el cruce de cada oportunidad abierta contra la evidencia de su etapa. No escribí nada en el CRM ni contacté a nadie.

# El embudo contra su evidencia · Operadora Logística de Colón Sintética · periodo 2026-11

**Entidad:** Operadora Logística de Colón Sintética (155745678-2-2019) · **Fecha de corte:** 2026-11-03 · **Procesado:** 2026-11-05 · **Agente:** Augusto, versión 1.6.0 · **Comando:** `pipeline-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Días | Cita |
|---|---|---|---|---|---|
| 1 | Sin el documento que exige la etapa (`stage_without_evidence`) | OPP-2803 · Suministro anual: «Compromiso», falta la propuesta y la orden de compra | 450,000.00 | — | `10-crm/hubspot-crm-exports-deals-2026-11-03.csv` fila 4 |
| 2 | Ídem | OPP-2827 · Cotización especial 27: «Negociación», falta la propuesta | 216,000.00 | — | fila 17 |
| 3 | Ídem | OPP-2807 · Implementación por fases: «Negociación», falta la propuesta | 198,000.00 | — | fila 8 |
| 4 | Ídem | OPP-2826 · Cotización especial 26: «Negociación», falta la propuesta | 198,000.00 | — | fila 16 |
| 5 | Ídem | OPP-2822 · Pedido marco 22: «Compromiso», falta la propuesta y la orden de compra | 180,000.00 | — | fila 12 |
| 6 | Ídem | OPP-2804 · Servicio de soporte: «Propuesta», falta la propuesta | 162,000.00 | — | fila 5 |
| 7 | Ídem | OPP-2821 · Pedido marco 21: «Compromiso», falta la propuesta y la orden de compra | 162,000.00 | — | fila 11 |
| 8 | Ídem | OPP-2820 · Pedido marco 20: «Compromiso», falta la propuesta y la orden de compra | 144,000.00 | — | fila 10 |
| 9 | Sin actividad en los días configurados (`stalled_opportunity`) | OPP-2823 · Prospecto 23: «Calificación», sin actividad desde el 2026-09-05 | 144,000.00 | 61 | fila 13 |
| 10 | Ídem | OPP-2805 · Ampliación de contrato: «Calificación», sin actividad desde el 2026-09-12 | 126,000.00 | 54 | fila 6 |
| 11 | Ídem | OPP-2825 · Prospecto 25: «Calificación», sin actividad desde el 2026-09-05 | 108,000.00 | 61 | fila 15 |
| 12 | Ídem | OPP-2824 · Prospecto 24: «Calificación», sin actividad desde el 2026-09-05 | 90,000.00 | 61 | fila 14 |

## El resultado

| Oportunidad | Etapa | Monto | Cierre | Falta | Días sin actividad | Veces corrido |
|---|---|---|---|---|---|---|
| OPP-2801 · Renovación de licencias | Ganada | 216,000.00 | 2026-10-10 | propuesta, orden compra | 26 | 0 |
| OPP-2802 · Proyecto de expansión | Ganada | 324,000.00 | 2026-10-22 | propuesta, orden compra | 14 | 0 |
| OPP-2803 · Suministro anual | Compromiso | 450,000.00 | 2026-11-20 | propuesta, orden compra | 6 | 0 |
| OPP-2804 · Servicio de soporte | Propuesta | 162,000.00 | 2026-12-15 | propuesta | 7 | 1 |
| OPP-2805 · Ampliación de contrato | Calificación | 126,000.00 | 2026-12-20 | — | 54 | 0 |
| OPP-2807 · Implementación por fases | Negociación | 198,000.00 | 2026-12-18 | propuesta | 5 | 1 |
| OPP-2808 · Venta de equipos | Ganada | 90,000.00 | 2026-10-05 | propuesta, orden compra | 31 | 0 |
| OPP-2820 · Pedido marco 20 | Compromiso | 144,000.00 | 2026-12-12 | propuesta, orden compra | 6 | 0 |
| OPP-2821 · Pedido marco 21 | Compromiso | 162,000.00 | 2026-12-12 | propuesta, orden compra | 6 | 0 |
| OPP-2822 · Pedido marco 22 | Compromiso | 180,000.00 | 2026-12-12 | propuesta, orden compra | 6 | 0 |
| OPP-2823 · Prospecto 23 | Calificación | 144,000.00 | 2026-12-18 | — | 61 | 0 |
| OPP-2824 · Prospecto 24 | Calificación | 90,000.00 | 2026-12-18 | — | 61 | 0 |
| OPP-2825 · Prospecto 25 | Calificación | 108,000.00 | 2026-12-18 | — | 61 | 0 |
| OPP-2826 · Cotización especial 26 | Negociación | 198,000.00 | 2026-12-10 | propuesta | 7 | 0 |
| OPP-2827 · Cotización especial 27 | Negociación | 216,000.00 | 2026-12-10 | propuesta | 7 | 0 |
| OPP-2828 · Venta directa 28 | Ganada | 54,000.00 | 2026-10-06 | propuesta, orden compra | 30 | 0 |
| OPP-2829 · Venta directa 29 | Ganada | 72,000.00 | 2026-10-07 | propuesta, orden compra | 29 | 0 |

Sin calificar a quien lleva cada oportunidad: la señal es de la oportunidad, no de la persona.

## Lo que no se pudo procesar

- `20-comite/`: la ficha no trae el pronóstico comprometido de 2026-11, así que no se compara.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `10-crm/hubspot-crm-exports-deals-2026-11-03.csv`
- Fuentes técnicas: F-04 (families/criterio-cco/FUENTES.es.md)

---
La corrida quedó registrada como `2026-11-05-pipeline-check-1`, con 9 hallazgos. El reporte completo está en `estado-comercial/155745678-2-2019-operadora-logistica-de-colon-sintetica/comercial/2026-11/reporte-pipeline-check.md`. Lo que se le mostró a la persona está en `.../corridas/salida-pipeline-check.md`.

En el bloque de arriba abrevié las citas repetidas de las filas 2 a 12. Cada una apunta al mismo archivo del CRM con su número de fila, y el reporte del motor las trae completas. Eso se ve distinto en el archivo `salida-pipeline-check.md`, que guarda el reporte entero.