# /criterio-sales:sales-setup comercial/45678901000175-solucoes-digitais-do-tiete

Augusto ya está configurado para Soluções Digitais do Tietê (CNPJ 45678901000175), periodo 2026-10. Hay 12 señales en el embudo: 4 oportunidades en «Compromisso» sin pedido de compra, 4 cuyo cierre se corrió 3 veces y 4 sin actividad desde hace más de 30 días.

- **Exportaciones del CRM:** las tres de oportunidades (2026-10-01, 2026-10-16 y 2026-11-03) son de Salesforce y traen todas las columnas. La de 2026-11-03 es la del historial de la fecha de cierre. No hubo columnas por mapear.
- **Términos:** quedaron aceptados a nombre de José Francisco Ñáñez. El comprobante está en `.criterio/terminos/aceptacion-criterio-sales-1.5.0-2026-11-05.md` y en su `.pdf`.
- **Marca:** dejé `_CRITERIO_COMERCIAL.txt` en la carpeta de la entidad.
- **Ficha:** registré las 16 evidencias de `30-evidencia/` (12 propuestas y 4 pedidos de compra). También registré el pronóstico que comprometió el acta del 2026-10-02, no el mejor escenario.

Esto es lo que salió:

# El embudo contra su evidencia · Soluções Digitais do Tietê · periodo 2026-10

**Entidad:** Soluções Digitais do Tietê (45678901000175) · **Fecha de corte:** 2026-11-03 · **Procesado:** 2026-11-05 · **Agente:** Augusto, versión 1.5.0 · **Comando:** `pipeline-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Días | Cita |
|---|---|---|---|---|---|
| 1 | `stage_without_evidence` | OPP-2703 · Fornecimento anual: está en «Compromisso» y la ficha no tiene la orden de compra | 1.250.000,00 | — | `10-crm/oportunidades-2026-11-03.csv` fila 4 |
| 2 | `stage_without_evidence` | OPP-2722 · Pedido-quadro 22: está en «Compromisso» y la ficha no tiene la orden de compra | 500.000,00 | — | fila 11 |
| 3 | `stage_without_evidence` | OPP-2721 · Pedido-quadro 21: está en «Compromisso» y la ficha no tiene la orden de compra | 450.000,00 | — | fila 10 |
| 4 | `stage_without_evidence` | OPP-2720 · Pedido-quadro 20: está en «Compromisso» y la ficha no tiene la orden de compra | 400.000,00 | — | fila 9 |
| 5 | `close_date_slipped` | OPP-2707 · Implementação por fases: la fecha de cierre se corrió 3 veces, de 2026-10-31 a 2026-12-18 | 550.000,00 | — | `10-crm/historico-2026-11-03.csv` filas 2–4 |
| 6 | `stalled_opportunity` | OPP-2723 · Prospecção 23: abierta en «Qualificação», sin actividad desde el 2026-09-05 | 400.000,00 | 61 | `oportunidades-2026-11-03.csv` fila 12 |
| 7 | `close_date_slipped` | OPP-2726 · Renovação anual 26: la fecha de cierre se corrió 3 veces, de 2026-11-08 a 2026-12-20 | 400.000,00 | — | historico filas 5–7 |
| 8 | `stalled_opportunity` | OPP-2705 · Ampliação de contrato: abierta en «Qualificação», sin actividad desde el 2026-09-12 | 350.000,00 | 54 | fila 6 |
| 9 | `close_date_slipped` | OPP-2728 · Renovação anual 28: la fecha de cierre se corrió 3 veces, de 2026-11-08 a 2026-12-20 | 350.000,00 | — | historico filas 11–13 |
| 10 | `stalled_opportunity` | OPP-2725 · Prospecção 25: abierta en «Qualificação», sin actividad desde el 2026-09-05 | 300.000,00 | 61 | fila 14 |
| 11 | `close_date_slipped` | OPP-2727 · Renovação anual 27: la fecha de cierre se corrió 3 veces, de 2026-11-08 a 2026-12-20 | 300.000,00 | — | historico filas 8–10 |
| 12 | `stalled_opportunity` | OPP-2724 · Prospecção 24: abierta en «Qualificação», sin actividad desde el 2026-09-05 | 250.000,00 | 61 | fila 13 |

## El resultado

Hay 19 oportunidades:
- **Ganadas (4):** OPP-2701, 2702, 2731 y 2732, por 600.000,00, 900.000,00, 150.000,00 y 200.000,00.
- **Abiertas (15):** de ellas, solo las cuatro en «Compromisso» de arriba no tienen el documento que exige su etapa.

Las señales son de cada oportunidad, no de quien la lleva.

## Lo que no se pudo procesar

Se procesó todo lo que llegó.

## Las preguntas que hice

Fueron 8. Para cada una usé la respuesta sugerida por los documentos: la carpeta, el periodo, el CRM, la tabla de etapas, los umbrales, dónde guardar el estado, la marca y los términos.

## Fuentes

`10-crm/historico-2026-11-03.csv` · `10-crm/oportunidades-2026-11-03.csv` · F-02

En la tabla de arriba agrupé las citas de filas. El reporte completo, sin cambios y con las 19 filas del resultado, está en `estado-comercial/45678901000175-solucoes-digitais-do-tiete/comercial/2026-10/reporte-pipeline-check.md`.

**Cuándo vuelvo:** sin reloj. No creé la tarea programada porque en esta sesión de prueba nadie dio un sí explícito. Se corre a mano con `/criterio-sales:sales-wake`.

La corrida quedó registrada como `2026-11-05-sales-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.