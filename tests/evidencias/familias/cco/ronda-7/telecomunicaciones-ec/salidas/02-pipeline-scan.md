# /criterio-sales:pipeline-scan 

Los términos están vigentes: los aceptó José Francisco Ñáñez el 2026-11-05. El inventario marcó como nuevos todos los documentos de la carpeta, aunque ya estaban procesados: la ficha de octubre ya tenía cada propuesta, cada orden de compra y el pronóstico comprometido, y coinciden con los documentos. No hubo nada que agregar. Este es el reporte del motor, tal cual:

# Qué cambió en el embudo · Telecomunicaciones Empresariales del Pichincha Sintéticas · periodo 2026-10

**Entidad:** Telecomunicaciones Empresariales del Pichincha Sintéticas (1790345688001) · **Fecha de corte:** 2026-11-03 · **Procesado:** 2026-11-05 · **Agente:** Augusto, versión 1.6.0 · **Comando:** `pipeline-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Lo comprometido supera lo que suman las oportunidades con evidencia, ponderadas por su etapa, más de la tolerancia configurada (`forecast_unsupported`) | 2026-10: se comprometieron 1,008,000.00 y lo cerrado más lo ponderado con evidencia suma 672,000.00; la tolerancia es 10 % | 336,000.00 | — | — | `20-comite/acta-comite-2026-10-02.docx, «Pronóstico de octubre»` · `10-crm/oportunidades-2026-11-03.xlsx` |
| 2 | Una oportunidad está en una etapa y no tiene el documento que esa etapa exige: la propuesta enviada, la orden de compra (`stage_without_evidence`) | OPP-2903 · Suministro anual: está en «Compromiso» y la ficha no tiene la orden de compra | 400,000.00 | — | — | `10-crm/oportunidades-2026-11-03.xlsx` fila 4 |
| 3 | Una oportunidad está en una etapa y no tiene el documento que esa etapa exige: la propuesta enviada, la orden de compra (`stage_without_evidence`) | OPP-2922 · Pedido marco 22: está en «Compromiso» y la ficha no tiene la orden de compra | 160,000.00 | — | — | `10-crm/oportunidades-2026-11-03.xlsx` fila 12 |
| 4 | Una oportunidad está en una etapa y no tiene el documento que esa etapa exige: la propuesta enviada, la orden de compra (`stage_without_evidence`) | OPP-2921 · Pedido marco 21: está en «Compromiso» y la ficha no tiene la orden de compra | 144,000.00 | — | — | `10-crm/oportunidades-2026-11-03.xlsx` fila 11 |
| 5 | Una oportunidad está en una etapa y no tiene el documento que esa etapa exige: la propuesta enviada, la orden de compra (`stage_without_evidence`) | OPP-2920 · Pedido marco 20: está en «Compromiso» y la ficha no tiene la orden de compra | 128,000.00 | — | — | `10-crm/oportunidades-2026-11-03.xlsx` fila 10 |
| 6 | Una oportunidad abierta no tiene actividad registrada en los días configurados (`stalled_opportunity`) | OPP-2923 · Prospecto 23: abierta en «Calificación», sin actividad desde el 2026-10-01 (35 días) | 128,000.00 | — | 35 | `10-crm/oportunidades-2026-11-03.xlsx` fila 13 |
| 7 | Una oportunidad abierta no tiene actividad registrada en los días configurados (`stalled_opportunity`) | OPP-2905 · Ampliación de contrato: abierta en «Calificación», sin actividad desde el 2026-10-01 (35 días) | 112,000.00 | — | 35 | `10-crm/oportunidades-2026-11-03.xlsx` fila 6 |
| 8 | Una oportunidad abierta no tiene actividad registrada en los días configurados (`stalled_opportunity`) | OPP-2925 · Prospecto 25: abierta en «Calificación», sin actividad desde el 2026-10-01 (35 días) | 96,000.00 | — | 35 | `10-crm/oportunidades-2026-11-03.xlsx` fila 15 |
| 9 | Una oportunidad abierta no tiene actividad registrada en los días configurados (`stalled_opportunity`) | OPP-2924 · Prospecto 24: abierta en «Calificación», sin actividad desde el 2026-10-01 (35 días) | 80,000.00 | — | 35 | `10-crm/oportunidades-2026-11-03.xlsx` fila 14 |

## El resultado

| Exportación | Fecha | Formato | Oportunidades |
|---|---|---|---|
| `10-crm/oportunidades-2026-10-01.xlsx` | 2026-10-01 | dynamics | 18 |
| `10-crm/oportunidades-2026-10-16.xlsx` | 2026-10-16 | dynamics | 18 |
| `10-crm/oportunidades-2026-11-03.xlsx` | 2026-11-03 | dynamics | 18 |

**Desde la exportación anterior:** 0 nuevas, 1 ganadas, 1 perdidas, 1 cambios de etapa, 0 de monto y 3 de fecha de cierre. **Evidencia en la ficha:** 18 documentos.

- **Etapa:** OPP-2903: Negociación → Compromiso
- **Fecha de cierre:** OPP-2904: 2026-12-10 → 2026-12-15; OPP-2906: 2026-10-30 → 2026-10-28; OPP-2907: 2026-11-30 → 2026-12-18

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `10-crm/oportunidades-2026-11-03.xlsx`
- `20-comite/acta-comite-2026-10-02.docx, «Pronóstico de octubre»`
- Fuentes técnicas: F-06 (families/criterio-cco/FUENTES.es.md)

---

La corrida quedó registrada como `2026-11-05-pipeline-scan-1`, y lo que se mostró arriba quedó en `estado-comercial/1790345688001-telecomunicaciones-empresariales-del-pichincha-sinteticas/corridas/salida-pipeline-scan.md`.