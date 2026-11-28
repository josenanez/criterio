# /criterio-campaigns:campaigns-wake 

Hoy solo tocaba `campaigns-scan`, por la revisión semanal. Los términos ya estaban aceptados y nadie dejó peticiones. No llegaron documentos nuevos ni cambiados, y la ficha del periodo ya tenía los resultados del informe, así que no hubo nada que agregar. El inventario propone mover a `20-soportes/` varios archivos de `10-piezas/`, `30-promociones/` y `50-campanas/`. Por su contenido parecen bien ubicados, así que no moví nada: lo decide quien administra la carpeta.

# Qué cambió en las campañas · Lojas Paulistas Sintéticas · periodo 2026-10

**Entidad:** Lojas Paulistas Sintéticas (33123456000190) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Próspero, versión 1.2.0 · **Comando:** `campaigns-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | La pauta facturada de una campaña supera su presupuesto más la tolerancia de la política (`campaign_over_budget`) | C-01 · Temporada de fim de ano: la pauta facturada suma 1,080,000 y el presupuesto es 1,000,000; la política tolera un 5 % más | 80.000,00 | — | — | `50-campanas/plano_de_marketing.xlsx` fila 2 |
| 2 | La pauta facturada de una campaña supera su presupuesto más la tolerancia de la política (`campaign_over_budget`) | C-32 · Dia da família: la pauta facturada suma 230,000 y el presupuesto es 200,000; la política tolera un 5 % más | 30.000,00 | — | — | `50-campanas/plano_de_marketing.xlsx` fila 8 |
| 3 | Hay pauta facturada después de la fecha de fin de la campaña (`campaign_ran_past_end`) | C-03 · Lançamento da coleção: terminaba el 2026-10-15 y hay pauta facturada hasta el 2026-10-31 (F-104) | 250.000,00 | — | 16 | `50-campanas/plano_de_marketing.xlsx` fila 4 · `50-campanas/notas_fiscais_de_midia.xlsx` fila 5 |
| 4 | Hay pauta facturada después de la fecha de fin de la campaña (`campaign_ran_past_end`) | C-42 · Verão: terminaba el 2026-09-30 y hay pauta facturada hasta el 2026-10-20 (F-42) | 90.000,00 | — | 20 | `50-campanas/plano_de_marketing.xlsx` fila 9 · `50-campanas/notas_fiscais_de_midia.xlsx` fila 9 |
| 5 | Una factura de pauta no tiene campaña del plan ni orden de compra (`media_invoice_unmatched`) | F-105 · Rádio Sintética: no dice a qué campaña pertenece y no tiene orden de compra | 70.000,00 | — | — | `50-campanas/notas_fiscais_de_midia.xlsx` fila 6 |
| 6 | Una factura de pauta no tiene campaña del plan ni orden de compra (`media_invoice_unmatched`) | F-22 · Imprensa Sintética: no dice a qué campaña pertenece y no tiene orden de compra | 40.000,00 | — | — | `50-campanas/notas_fiscais_de_midia.xlsx` fila 10 |
| 7 | El resultado reportado no coincide con la exportación de la plataforma para el mismo corte, más allá de la tolerancia (`result_differs_from_platform`) | C-01 · Vendas atribuídas: el informe reporta 4,600 y la plataforma 4,100 al 2026-10-31; la política tolera un 2 % | 500,00 | — | — | `50-campanas/relatorio_de_resultados_2026-10.pdf` · `50-campanas/resultados_da_plataforma.xlsx` fila 2 |
| 8 | El resultado reportado no coincide con la exportación de la plataforma para el mismo corte, más allá de la tolerancia (`result_differs_from_platform`) | C-03 · Visitas à loja: el informe reporta 3,100 y la plataforma 2,850 al 2026-10-31; la política tolera un 2 % | 250,00 | — | — | `50-campanas/relatorio_de_resultados_2026-10.pdf` · `50-campanas/resultados_da_plataforma.xlsx` fila 3 |
| 9 | Una campaña no tiene meta ni indicador de medición (`campaign_without_goal`) | C-02 · Clientes recorrentes: el plan no le fija meta ni indicador | — | — | — | `50-campanas/plano_de_marketing.xlsx` fila 3 |
| 10 | Una campaña no tiene meta ni indicador de medición (`campaign_without_goal`) | C-22 · Aniversário da rede: el plan no le fija meta ni indicador | — | — | — | `50-campanas/plano_de_marketing.xlsx` fila 7 |

## El resultado

**Campañas en el plan:** 8 · **Facturas de pauta:** 9 · **Resultados reportados en la ficha:** 3.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `50-campanas/notas_fiscais_de_midia.xlsx`
- `50-campanas/plano_de_marketing.xlsx`
- `50-campanas/relatorio_de_resultados_2026-10.pdf`
- `50-campanas/resultados_da_plataforma.xlsx`
- Fuentes técnicas: F-02 (families/criterio-cmo/FUENTES.es.md)

---

Dejé registradas las dos corridas con el caso `2026-10`: `2026-11-25-campaigns-scan-2` y `2026-11-25-campaigns-wake-1`.