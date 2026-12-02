# /criterio-sales:pipeline-scan 

No llegó ningún documento nuevo desde la corrida de configuración. Las 3 exportaciones de HubSpot, los 18 documentos de evidencia y el acta del comité ya estaban en la ficha, y la conversión confirmó que su texto no cambió, así que no hubo nada nuevo que llevar a la ficha. Esto es lo que se mostró y quedó registrado:

---

Esta corrida no trajo documentos nuevos: las exportaciones, la evidencia y el acta del comité son los mismos que ya estaban en la ficha, y sus textos no cambiaron. El inventario los marcó a todos como nuevos porque no había un inventario de una corrida anterior contra el cual compararlos.
Las señales son las mismas nueve de la corrida de configuración. El reporte del motor, tal cual:

# Qué cambió en el embudo · Operadora Logística de Colón Sintética · periodo 2026-10

**Entidad:** Operadora Logística de Colón Sintética (155745678-2-2019) · **Fecha de corte:** 2026-11-03 · **Procesado:** 2026-11-05 · **Agente:** Augusto, versión 1.6.0 · **Comando:** `pipeline-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Lo comprometido supera lo que suman las oportunidades con evidencia, ponderadas por su etapa, más de la tolerancia configurada (`forecast_unsupported`) | 2026-10: se comprometieron 1,134,000.00 y lo cerrado más lo ponderado con evidencia suma 756,000.00; la tolerancia es 10 % | 378,000.00 | — | — | `20-comite/acta-comite-2026-10-02.docx, sección «Pronóstico de octubre»` · `10-crm/hubspot-crm-exports-deals-2026-11-03.csv` |
| 2 | Una oportunidad está en una etapa y no tiene el documento que esa etapa exige: la propuesta enviada, la orden de compra (`stage_without_evidence`) | OPP-2803 · Suministro anual: está en «Compromiso» y la ficha no tiene la orden de compra | 450,000.00 | — | — | `10-crm/hubspot-crm-exports-deals-2026-11-03.csv` fila 4 |
| 3 | Una oportunidad está en una etapa y no tiene el documento que esa etapa exige: la propuesta enviada, la orden de compra (`stage_without_evidence`) | OPP-2822 · Pedido marco 22: está en «Compromiso» y la ficha no tiene la orden de compra | 180,000.00 | — | — | `10-crm/hubspot-crm-exports-deals-2026-11-03.csv` fila 12 |
| 4 | Una oportunidad está en una etapa y no tiene el documento que esa etapa exige: la propuesta enviada, la orden de compra (`stage_without_evidence`) | OPP-2821 · Pedido marco 21: está en «Compromiso» y la ficha no tiene la orden de compra | 162,000.00 | — | — | `10-crm/hubspot-crm-exports-deals-2026-11-03.csv` fila 11 |
| 5 | Una oportunidad está en una etapa y no tiene el documento que esa etapa exige: la propuesta enviada, la orden de compra (`stage_without_evidence`) | OPP-2820 · Pedido marco 20: está en «Compromiso» y la ficha no tiene la orden de compra | 144,000.00 | — | — | `10-crm/hubspot-crm-exports-deals-2026-11-03.csv` fila 10 |
| 6 | Una oportunidad abierta no tiene actividad registrada en los días configurados (`stalled_opportunity`) | OPP-2823 · Prospecto 23: abierta en «Calificación», sin actividad desde el 2026-09-05 (61 días) | 144,000.00 | — | 61 | `10-crm/hubspot-crm-exports-deals-2026-11-03.csv` fila 13 |
| 7 | Una oportunidad abierta no tiene actividad registrada en los días configurados (`stalled_opportunity`) | OPP-2805 · Ampliación de contrato: abierta en «Calificación», sin actividad desde el 2026-09-12 (54 días) | 126,000.00 | — | 54 | `10-crm/hubspot-crm-exports-deals-2026-11-03.csv` fila 6 |
| 8 | Una oportunidad abierta no tiene actividad registrada en los días configurados (`stalled_opportunity`) | OPP-2825 · Prospecto 25: abierta en «Calificación», sin actividad desde el 2026-09-05 (61 días) | 108,000.00 | — | 61 | `10-crm/hubspot-crm-exports-deals-2026-11-03.csv` fila 15 |
| 9 | Una oportunidad abierta no tiene actividad registrada en los días configurados (`stalled_opportunity`) | OPP-2824 · Prospecto 24: abierta en «Calificación», sin actividad desde el 2026-09-05 (61 días) | 90,000.00 | — | 61 | `10-crm/hubspot-crm-exports-deals-2026-11-03.csv` fila 14 |

## El resultado

| Exportación | Fecha | Formato | Oportunidades |
|---|---|---|---|
| `10-crm/hubspot-crm-exports-deals-2026-10-01.csv` | 2026-10-01 | hubspot | 18 |
| `10-crm/hubspot-crm-exports-deals-2026-10-16.csv` | 2026-10-16 | hubspot | 18 |
| `10-crm/hubspot-crm-exports-deals-2026-11-03.csv` | 2026-11-03 | hubspot | 18 |

**Desde la exportación anterior:** 0 nuevas, 1 ganadas, 1 perdidas, 1 cambios de etapa, 0 de monto y 3 de fecha de cierre. **Evidencia en la ficha:** 18 documentos.

- **Etapa:** OPP-2803: Negociación → Compromiso
- **Fecha de cierre:** OPP-2804: 2026-12-10 → 2026-12-15; OPP-2806: 2026-10-30 → 2026-10-28; OPP-2807: 2026-11-30 → 2026-12-18

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `10-crm/hubspot-crm-exports-deals-2026-11-03.csv`
- `20-comite/acta-comite-2026-10-02.docx, sección «Pronóstico de octubre»`
- Fuentes técnicas: F-04 (families/criterio-cco/FUENTES.es.md)

---

- **Términos:** vigentes. José Francisco Ñáñez aceptó la versión 1.6 el 2026-11-05, así que no hubo que registrar nada.
- **Corrida registrada** como `2026-11-05-pipeline-scan-1`, con 9 hallazgos. Lo que se mostró quedó en `estado-comercial/155745678-2-2019-operadora-logistica-de-colon-sintetica/corridas/salida-pipeline-scan.md`.
- **Preguntas:** no surgió ninguna.