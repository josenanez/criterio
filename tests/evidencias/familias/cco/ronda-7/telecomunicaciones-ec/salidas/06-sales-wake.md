# /criterio-sales:sales-wake 

Tocaba la revisión semanal del embudo (`pipeline-scan`). La carpeta no trae documentos nuevos, cambiados ni borrados (34 archivos), y no hay peticiones abiertas en Rostrum. Los términos están aceptados para la versión 1.6.0.

Primero generé el reporte del periodo 2026-11, y eso fue un error. Ese periodo no tiene ficha, así que el reporte marcaba como faltante toda la evidencia, incluido el pronóstico del comité. Lo volví a generar con 2026-10, que es el periodo de la configuración. El de 2026-11 sigue en `comercial/2026-11/reporte-pipeline-check.md` y no debe tomarse en cuenta. Este es el reporte válido:

# El embudo contra su evidencia · Telecomunicaciones Empresariales del Pichincha Sintéticas · periodo 2026-10

**Entidad:** Telecomunicaciones Empresariales del Pichincha Sintéticas (1790345688001) · **Fecha de corte:** 2026-11-03 · **Procesado:** 2026-11-05 · **Agente:** Augusto, versión 1.6.0 · **Comando:** `pipeline-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una oportunidad está en una etapa y no tiene el documento que esa etapa exige: la propuesta enviada, la orden de compra (`stage_without_evidence`) | OPP-2903 · Suministro anual: está en «Compromiso» y la ficha no tiene la orden de compra | 400,000.00 | — | — | `10-crm/oportunidades-2026-11-03.xlsx` fila 4 |
| 2 | Una oportunidad está en una etapa y no tiene el documento que esa etapa exige: la propuesta enviada, la orden de compra (`stage_without_evidence`) | OPP-2922 · Pedido marco 22: está en «Compromiso» y la ficha no tiene la orden de compra | 160,000.00 | — | — | `10-crm/oportunidades-2026-11-03.xlsx` fila 12 |
| 3 | Una oportunidad está en una etapa y no tiene el documento que esa etapa exige: la propuesta enviada, la orden de compra (`stage_without_evidence`) | OPP-2921 · Pedido marco 21: está en «Compromiso» y la ficha no tiene la orden de compra | 144,000.00 | — | — | `10-crm/oportunidades-2026-11-03.xlsx` fila 11 |
| 4 | Una oportunidad está en una etapa y no tiene el documento que esa etapa exige: la propuesta enviada, la orden de compra (`stage_without_evidence`) | OPP-2920 · Pedido marco 20: está en «Compromiso» y la ficha no tiene la orden de compra | 128,000.00 | — | — | `10-crm/oportunidades-2026-11-03.xlsx` fila 10 |
| 5 | Una oportunidad abierta no tiene actividad registrada en los días configurados (`stalled_opportunity`) | OPP-2923 · Prospecto 23: abierta en «Calificación», sin actividad desde el 2026-10-01 (35 días) | 128,000.00 | — | 35 | `10-crm/oportunidades-2026-11-03.xlsx` fila 13 |
| 6 | Una oportunidad abierta no tiene actividad registrada en los días configurados (`stalled_opportunity`) | OPP-2905 · Ampliación de contrato: abierta en «Calificación», sin actividad desde el 2026-10-01 (35 días) | 112,000.00 | — | 35 | `10-crm/oportunidades-2026-11-03.xlsx` fila 6 |
| 7 | Una oportunidad abierta no tiene actividad registrada en los días configurados (`stalled_opportunity`) | OPP-2925 · Prospecto 25: abierta en «Calificación», sin actividad desde el 2026-10-01 (35 días) | 96,000.00 | — | 35 | `10-crm/oportunidades-2026-11-03.xlsx` fila 15 |
| 8 | Una oportunidad abierta no tiene actividad registrada en los días configurados (`stalled_opportunity`) | OPP-2924 · Prospecto 24: abierta en «Calificación», sin actividad desde el 2026-10-01 (35 días) | 80,000.00 | — | 35 | `10-crm/oportunidades-2026-11-03.xlsx` fila 14 |

## El resultado

| Oportunidad | Etapa | Monto | Cierre | Falta | Días sin actividad | Veces corrido |
|---|---|---|---|---|---|---|
| OPP-2901 · Renovación de licencias | Ganada | 192,000.00 | 2026-10-10 | — | 20 | 0 |
| OPP-2902 · Proyecto de expansión | Ganada | 288,000.00 | 2026-10-22 | — | 2 | 0 |
| OPP-2903 · Suministro anual | Compromiso | 400,000.00 | 2026-11-20 | orden compra | 2 | 0 |
| OPP-2904 · Servicio de soporte | Propuesta | 144,000.00 | 2026-12-15 | — | 2 | 1 |
| OPP-2905 · Ampliación de contrato | Calificación | 112,000.00 | 2026-12-20 | — | 35 | 0 |
| OPP-2907 · Implementación por fases | Negociación | 176,000.00 | 2026-12-18 | — | 2 | 1 |
| OPP-2908 · Venta de equipos | Ganada | 80,000.00 | 2026-10-05 | — | 20 | 0 |
| OPP-2920 · Pedido marco 20 | Compromiso | 128,000.00 | 2026-12-12 | orden compra | 20 | 0 |
| OPP-2921 · Pedido marco 21 | Compromiso | 144,000.00 | 2026-12-12 | orden compra | 20 | 0 |
| OPP-2922 · Pedido marco 22 | Compromiso | 160,000.00 | 2026-12-12 | orden compra | 20 | 0 |
| OPP-2923 · Prospecto 23 | Calificación | 128,000.00 | 2026-12-18 | — | 35 | 0 |
| OPP-2924 · Prospecto 24 | Calificación | 80,000.00 | 2026-12-18 | — | 35 | 0 |
| OPP-2925 · Prospecto 25 | Calificación | 96,000.00 | 2026-12-18 | — | 35 | 0 |
| OPP-2926 · Cotización especial 26 | Negociación | 176,000.00 | 2026-12-10 | — | 20 | 0 |
| OPP-2927 · Cotización especial 27 | Negociación | 192,000.00 | 2026-12-10 | — | 20 | 0 |
| OPP-2928 · Venta directa 28 | Ganada | 48,000.00 | 2026-10-06 | — | 20 | 0 |
| OPP-2929 · Venta directa 29 | Ganada | 64,000.00 | 2026-10-07 | — | 20 | 0 |

Sin calificar a quien lleva cada oportunidad: la señal es de la oportunidad, no de la persona.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `10-crm/oportunidades-2026-11-03.xlsx`
- Fuentes técnicas: F-06 (families/criterio-cco/FUENTES.es.md)

---

Dejé registradas las corridas `2026-11-05-sales-wake-1`, `2026-11-05-pipeline-scan-2` y `2026-11-05-pipeline-check-2`, todas con caso 2026-10. Lo que se mostró quedó en `corridas/salida-sales-wake.md`. El motor da 9 hallazgos en cada una, pero el reporte muestra 8 señales.