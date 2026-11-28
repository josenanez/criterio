# /criterio-campaigns:campaigns-wake 

Hoy tocaba la revisión semanal (`campaigns-scan`) del Banco de la Sierra Sintético. No hay peticiones abiertas en Rostrum y los términos están vigentes. No llegaron documentos nuevos ni cambiados, y la ficha ya tenía los tres resultados del informe, así que no hubo nada que pasar a ella.

# Qué cambió en las campañas · Banco de la Sierra Sintético · periodo 2026-10

**Entidad:** Banco de la Sierra Sintético (1790246813001) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Próspero, versión 1.3.0 · **Comando:** `campaigns-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | La pauta facturada de una campaña supera su presupuesto más la tolerancia de la política (`campaign_over_budget`) | C-01 · Temporada de fin de año: la pauta facturada suma 27,000 y el presupuesto es 25,000; la política tolera un 5 % más | 2,000.00 | — | — | `50-campanas/plan_de_mercadeo.xlsx` fila 2 |
| 2 | La pauta facturada de una campaña supera su presupuesto más la tolerancia de la política (`campaign_over_budget`) | C-32 · Día de la familia: la pauta facturada suma 5,750 y el presupuesto es 5,000; la política tolera un 5 % más | 750.00 | — | — | `50-campanas/plan_de_mercadeo.xlsx` fila 8 |
| 3 | Hay pauta facturada después de la fecha de fin de la campaña (`campaign_ran_past_end`) | C-03 · Lanzamiento de la colección: terminaba el 2026-10-15 y hay pauta facturada hasta el 2026-10-31 (F-104) | 6,250.00 | — | 16 | `50-campanas/plan_de_mercadeo.xlsx` fila 4 · `50-campanas/facturas_de_pauta.xlsx` fila 5 |
| 4 | Hay pauta facturada después de la fecha de fin de la campaña (`campaign_ran_past_end`) | C-42 · Verano: terminaba el 2026-09-30 y hay pauta facturada hasta el 2026-10-20 (F-42) | 2,250.00 | — | 20 | `50-campanas/plan_de_mercadeo.xlsx` fila 9 · `50-campanas/facturas_de_pauta.xlsx` fila 9 |
| 5 | Una factura de pauta no tiene campaña del plan ni orden de compra (`media_invoice_unmatched`) | F-105 · Radio Sintética: no dice a qué campaña pertenece y no tiene orden de compra | 1,750.00 | — | — | `50-campanas/facturas_de_pauta.xlsx` fila 6 |
| 6 | Una factura de pauta no tiene campaña del plan ni orden de compra (`media_invoice_unmatched`) | F-22 · Prensa Sintética: no dice a qué campaña pertenece y no tiene orden de compra | 1,000.00 | — | — | `50-campanas/facturas_de_pauta.xlsx` fila 10 |
| 7 | El resultado reportado no coincide con la exportación de la plataforma para el mismo corte, más allá de la tolerancia (`result_differs_from_platform`) | C-01 · Ventas atribuidas: el informe reporta 4,600 y la plataforma 4,100 al 2026-10-31; la política tolera un 2 % | 500.00 | — | — | `50-campanas/informe_de_resultados_2026-10.pdf` · `50-campanas/resultados_plataforma.xlsx` fila 2 |
| 8 | El resultado reportado no coincide con la exportación de la plataforma para el mismo corte, más allá de la tolerancia (`result_differs_from_platform`) | C-03 · Visitas a la tienda: el informe reporta 3,100 y la plataforma 2,850 al 2026-10-31; la política tolera un 2 % | 250.00 | — | — | `50-campanas/informe_de_resultados_2026-10.pdf` · `50-campanas/resultados_plataforma.xlsx` fila 3 |
| 9 | Una campaña no tiene meta ni indicador de medición (`campaign_without_goal`) | C-02 · Clientes recurrentes: el plan no le fija meta ni indicador | — | — | — | `50-campanas/plan_de_mercadeo.xlsx` fila 3 |
| 10 | Una campaña no tiene meta ni indicador de medición (`campaign_without_goal`) | C-22 · Aniversario: el plan no le fija meta ni indicador | — | — | — | `50-campanas/plan_de_mercadeo.xlsx` fila 7 |

## El resultado

**Campañas en el plan:** 8 · **Facturas de pauta:** 9 · **Resultados reportados en la ficha:** 3.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `50-campanas/facturas_de_pauta.xlsx`
- `50-campanas/informe_de_resultados_2026-10.pdf`
- `50-campanas/plan_de_mercadeo.xlsx`
- `50-campanas/resultados_plataforma.xlsx`
- Fuentes técnicas: F-02 (families/criterio-cmo/FUENTES.es.md)

---

Las dos corridas quedaron registradas con el caso 2026-10: `2026-11-25-campaigns-scan-2` y `2026-11-25-campaigns-wake-1`. Hoy solo tocaba la revisión; no se corrieron budget-check, invoice-check ni result-check. Para cada señal decide el área de mercadeo, junto con quien firma el informe.