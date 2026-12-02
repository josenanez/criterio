# /criterio-sales:sales-setup comercial/1790345688001-telecomunicaciones-empresariales-del-pichincha-sinteticas

Soy Augusto. Pongo el embudo al lado de su evidencia y el pronóstico al lado de lo que lo sostiene; no califico a quien vende.

Augusto quedó listo sobre esta entidad. Como nadie iba a responder, en cada pregunta tomé la respuesta que sugieren los documentos:

- **Carpeta:** 1. `comercial/1790345688001-telecomunicaciones-empresariales-del-pichincha-sinteticas`, que tiene 00-referencia/, 10-crm/, 20-comite/, 30-evidencia/, 40-cotizaciones/ y 50-comisiones/. Era la única candidata, así que la tomé.
- **Entidad:** Telecomunicaciones Empresariales del Pichincha Sintéticas, RUC 1790345688001, Ecuador, en USD.
- **Periodo:** 2026-10, el del acta del comité del 2 de octubre.
- **CRM:** las tres exportaciones son de Dynamics 365 Sales, no de Salesforce como traía el ejemplo de configuración; lo corregí. Las del 2026-10-01, 2026-10-16 y 2026-11-03 traen 18 filas cada una y ninguna columna falta.
- **Etapas:** las de `00-referencia/etapas.csv`. «Propuesta» exige la propuesta y «Compromiso» exige la orden de compra.
- **Umbrales:** una oportunidad se detiene con 30 días sin actividad y su cierre puede correrse hasta 2 veces. Ambos valores salen de `00-referencia/politica-comercial.md`.
- **Estado:** queda en `estado-comercial/1790345688001-telecomunicaciones-empresariales-del-pichincha-sinteticas`. La configuración está en `.criterio/comercial/1790345688001/config.json`.
- **Términos 1.6:** los aceptó José Francisco Ñáñez el 2026-11-05. El comprobante quedó en `.criterio/terminos/aceptacion-criterio-sales-1.6.0-2026-11-05.md` y en `.pdf`.
- **Marca `_CRITERIO_COMERCIAL.txt`:** no la dejé, porque nadie la autorizó.

En la ficha de octubre registré las 18 evidencias de 30-evidencia/ (13 propuestas y 5 órdenes de compra) y el pronóstico que comprometió el comité en el acta. Dejé fuera los datos de contacto de los clientes que traían las propuestas.

Las cuatro oportunidades en «Compromiso» no tienen orden de compra en 30-evidencia/, y cuatro en «Calificación» están detenidas. El motor también marcó el pronóstico comprometido como sin respaldo. Esa señal no entra en este reporte; la detalla `/criterio-sales:forecast-check`.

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

**Cuándo vuelvo:** sin reloj, porque nadie confirmó la tarea programada. Se corre a mano con `/criterio-sales:sales-wake`.

La corrida quedó registrada como `2026-11-05-sales-setup-1`, y lo que te mostré está en `estado-comercial/1790345688001-telecomunicaciones-empresariales-del-pichincha-sinteticas/corridas/salida-sales-setup.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.