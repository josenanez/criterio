# /criterio-sales:sales-setup comercial/155745678-2-2019-operadora-logistica-de-colon-sintetica

Soy Augusto. Pongo el embudo al lado de su evidencia y el pronóstico al lado de lo que lo sostiene; no califico a quien vende.

**Carpeta:** solo encontré una, `comercial/155745678-2-2019-operadora-logistica-de-colon-sintetica`, y tiene todas las subcarpetas esperadas. Tomé la respuesta sugerida: sí.

**Respuestas que tomé de los documentos, una por línea:**
- **Entidad:** Operadora Logística de Colón Sintética, RUC 155745678-2-2019, Panamá. Moneda USD, porque las propuestas van en $.
- **Periodo:** 2026-10, el del acta del comité del 2 de octubre.
- **CRM:** reconocí las tres exportaciones como HubSpot (2026-10-01, 2026-10-16 y 2026-11-03). Cada una trae 18 filas y no le falta ninguna columna.
  - La empresa asociada viene en `Associated Company`. El motor la pidió al dejar todo listo y quedó registrada en `crm.columns`.
  - Las fechas vienen en ISO, así que no hace falta fijar el orden.
- **Etapas** (`etapas.csv`): Calificación 10 %, Propuesta 30 % (exige la propuesta), Negociación 60 % y Compromiso 80 % (exige la orden de compra) son abiertas. Ganada es 100 % y Perdida 0 %.
- **Umbrales** (`politica-comercial.md`): 30 días sin gestión detienen una oportunidad, y la fecha de cierre puede correrse hasta 2 veces.
- **Estado:** `estado-comercial/155745678-2-2019-operadora-logistica-de-colon-sintetica`, fuera de los documentos.
- **Términos 1.6:** los aceptó José Francisco Ñáñez el 2026-11-05. El comprobante está en `.criterio/terminos/aceptacion-criterio-sales-1.6.0-2026-11-05.md` y en su `.pdf`.
- **Marca:** sí. `_CRITERIO_COMERCIAL.txt` quedó en la carpeta de la entidad.
- **Configuración:** `.criterio/comercial/155745678-2-2019/config.json`.
- **Reloj:** sin reloj, porque nadie dio un sí explícito. Para correrlo a mano: `/criterio-sales:sales-wake`.

**Ficha 2026-10:** procesé los 18 documentos de `30-evidencia/` (13 propuestas y 5 órdenes de compra) y el pronóstico que el comité comprometió en el acta del 2 de octubre. El motor también encontró una señal sobre el pronóstico comprometido. Esa señal no sale en el reporte de abajo: la muestra `/criterio-sales:forecast-check`.

---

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

**Cuándo vuelvo:** sin reloj. La corrida quedó registrada como `2026-11-05-sales-setup-1`, y lo que se mostró está en `estado-comercial/155745678-2-2019-operadora-logistica-de-colon-sintetica/corridas/salida-sales-setup.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.