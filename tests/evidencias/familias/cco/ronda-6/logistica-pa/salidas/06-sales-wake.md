# /criterio-sales:sales-wake 

Toca `pipeline-scan`: la revisión semanal del embudo. El barrido no encontró nada nuevo, cambiado ni borrado en la carpeta, así que la ficha sigue igual.
El reporte es del periodo de la configuración, 2026-10, que es donde está la ficha con la evidencia. El periodo 2026-11 no tiene ficha ni acta del comité, y por eso el reporte de 2026-11 marcaba como faltantes documentos que sí están.

# El embudo contra su evidencia · Operadora Logística de Colón Sintética · periodo 2026-10

**Entidad:** Operadora Logística de Colón Sintética (155745678-2-2019) · **Fecha de corte:** 2026-11-03 · **Procesado:** 2026-11-05 · **Agente:** Augusto, versión 1.6.0 · **Comando:** `pipeline-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una oportunidad está en una etapa y no tiene el documento que esa etapa exige: la propuesta enviada, la orden de compra (`stage_without_evidence`) | OPP-2803 · Suministro anual: está en «Compromiso» y la ficha no tiene la orden de compra | 450,000.00 | — | — | `10-crm/hubspot-crm-exports-deals-2026-11-03.csv` fila 4 |
| 2 | Una oportunidad está en una etapa y no tiene el documento que esa etapa exige: la propuesta enviada, la orden de compra (`stage_without_evidence`) | OPP-2822 · Pedido marco 22: está en «Compromiso» y la ficha no tiene la orden de compra | 180,000.00 | — | — | `10-crm/hubspot-crm-exports-deals-2026-11-03.csv` fila 12 |
| 3 | Una oportunidad está en una etapa y no tiene el documento que esa etapa exige: la propuesta enviada, la orden de compra (`stage_without_evidence`) | OPP-2821 · Pedido marco 21: está en «Compromiso» y la ficha no tiene la orden de compra | 162,000.00 | — | — | `10-crm/hubspot-crm-exports-deals-2026-11-03.csv` fila 11 |
| 4 | Una oportunidad está en una etapa y no tiene el documento que esa etapa exige: la propuesta enviada, la orden de compra (`stage_without_evidence`) | OPP-2820 · Pedido marco 20: está en «Compromiso» y la ficha no tiene la orden de compra | 144,000.00 | — | — | `10-crm/hubspot-crm-exports-deals-2026-11-03.csv` fila 10 |
| 5 | Una oportunidad abierta no tiene actividad registrada en los días configurados (`stalled_opportunity`) | OPP-2823 · Prospecto 23: abierta en «Calificación», sin actividad desde el 2026-09-05 (61 días) | 144,000.00 | — | 61 | `10-crm/hubspot-crm-exports-deals-2026-11-03.csv` fila 13 |
| 6 | Una oportunidad abierta no tiene actividad registrada en los días configurados (`stalled_opportunity`) | OPP-2805 · Ampliación de contrato: abierta en «Calificación», sin actividad desde el 2026-09-12 (54 días) | 126,000.00 | — | 54 | `10-crm/hubspot-crm-exports-deals-2026-11-03.csv` fila 6 |
| 7 | Una oportunidad abierta no tiene actividad registrada en los días configurados (`stalled_opportunity`) | OPP-2825 · Prospecto 25: abierta en «Calificación», sin actividad desde el 2026-09-05 (61 días) | 108,000.00 | — | 61 | `10-crm/hubspot-crm-exports-deals-2026-11-03.csv` fila 15 |
| 8 | Una oportunidad abierta no tiene actividad registrada en los días configurados (`stalled_opportunity`) | OPP-2824 · Prospecto 24: abierta en «Calificación», sin actividad desde el 2026-09-05 (61 días) | 90,000.00 | — | 61 | `10-crm/hubspot-crm-exports-deals-2026-11-03.csv` fila 14 |

## El resultado

| Oportunidad | Etapa | Monto | Cierre | Falta | Días sin actividad | Veces corrido |
|---|---|---|---|---|---|---|
| OPP-2801 · Renovación de licencias | Ganada | 216,000.00 | 2026-10-10 | — | 26 | 0 |
| OPP-2802 · Proyecto de expansión | Ganada | 324,000.00 | 2026-10-22 | — | 14 | 0 |
| OPP-2803 · Suministro anual | Compromiso | 450,000.00 | 2026-11-20 | orden compra | 6 | 0 |
| OPP-2804 · Servicio de soporte | Propuesta | 162,000.00 | 2026-12-15 | — | 7 | 1 |
| OPP-2805 · Ampliación de contrato | Calificación | 126,000.00 | 2026-12-20 | — | 54 | 0 |
| OPP-2807 · Implementación por fases | Negociación | 198,000.00 | 2026-12-18 | — | 5 | 1 |
| OPP-2808 · Venta de equipos | Ganada | 90,000.00 | 2026-10-05 | — | 31 | 0 |
| OPP-2820 · Pedido marco 20 | Compromiso | 144,000.00 | 2026-12-12 | orden compra | 6 | 0 |
| OPP-2821 · Pedido marco 21 | Compromiso | 162,000.00 | 2026-12-12 | orden compra | 6 | 0 |
| OPP-2822 · Pedido marco 22 | Compromiso | 180,000.00 | 2026-12-12 | orden compra | 6 | 0 |
| OPP-2823 · Prospecto 23 | Calificación | 144,000.00 | 2026-12-18 | — | 61 | 0 |
| OPP-2824 · Prospecto 24 | Calificación | 90,000.00 | 2026-12-18 | — | 61 | 0 |
| OPP-2825 · Prospecto 25 | Calificación | 108,000.00 | 2026-12-18 | — | 61 | 0 |
| OPP-2826 · Cotización especial 26 | Negociación | 198,000.00 | 2026-12-10 | — | 7 | 0 |
| OPP-2827 · Cotización especial 27 | Negociación | 216,000.00 | 2026-12-10 | — | 7 | 0 |
| OPP-2828 · Venta directa 28 | Ganada | 54,000.00 | 2026-10-06 | — | 30 | 0 |
| OPP-2829 · Venta directa 29 | Ganada | 72,000.00 | 2026-10-07 | — | 29 | 0 |

Sin calificar a quien lleva cada oportunidad: la señal es de la oportunidad, no de la persona.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `10-crm/hubspot-crm-exports-deals-2026-11-03.csv`
- Fuentes técnicas: F-04 (families/criterio-cco/FUENTES.es.md)

---

Queda registrado:
- La corrida `sales-wake` es `2026-11-05-sales-wake-1`.
- `pipeline-scan` y `pipeline-check` quedaron registrados como `-2`, con el caso 2026-10.

Antes de cambiar al periodo 2026-10 corrí una vez el reporte de 2026-11, y eso volvió a escribir `estado-comercial/155745678-2-2019-operadora-logistica-de-colon-sintetica/comercial/2026-11/reporte-pipeline-check.md`. Ese archivo dice que faltan propuestas que sí están en `30-evidencia/`. No hay que tomarlo en cuenta hasta que exista la ficha de 2026-11.