# /criterio-campaigns:budget-check 

Términos vigentes (versión 1.6). Hay seis señales abiertas en el periodo 2026-11: dos campañas sobre su presupuesto, dos con pauta facturada después de su fin y dos sin meta.

# Cada campaña contra su presupuesto · Lojas Paulistas Sintéticas · periodo 2026-11

**Entidad:** Lojas Paulistas Sintéticas (33123456000190) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Próspero, versión 1.2.0 · **Comando:** `budget-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | La pauta facturada de una campaña supera su presupuesto más la tolerancia de la política (`campaign_over_budget`) | C-01 · Temporada de fim de ano: la pauta facturada suma 1,080,000 y el presupuesto es 1,000,000; la política tolera un 5 % más | 80.000,00 | — | — | `50-campanas/plano_de_marketing.xlsx` fila 2 |
| 2 | La pauta facturada de una campaña supera su presupuesto más la tolerancia de la política (`campaign_over_budget`) | C-32 · Dia da família: la pauta facturada suma 230,000 y el presupuesto es 200,000; la política tolera un 5 % más | 30.000,00 | — | — | `50-campanas/plano_de_marketing.xlsx` fila 8 |
| 3 | Hay pauta facturada después de la fecha de fin de la campaña (`campaign_ran_past_end`) | C-03 · Lançamento da coleção: terminaba el 2026-10-15 y hay pauta facturada hasta el 2026-10-31 (F-104) | 250.000,00 | — | 16 | `50-campanas/plano_de_marketing.xlsx` fila 4 · `50-campanas/notas_fiscais_de_midia.xlsx` fila 5 |
| 4 | Hay pauta facturada después de la fecha de fin de la campaña (`campaign_ran_past_end`) | C-42 · Verão: terminaba el 2026-09-30 y hay pauta facturada hasta el 2026-10-20 (F-42) | 90.000,00 | — | 20 | `50-campanas/plano_de_marketing.xlsx` fila 9 · `50-campanas/notas_fiscais_de_midia.xlsx` fila 9 |
| 5 | Una campaña no tiene meta ni indicador de medición (`campaign_without_goal`) | C-02 · Clientes recorrentes: el plan no le fija meta ni indicador | — | — | — | `50-campanas/plano_de_marketing.xlsx` fila 3 |
| 6 | Una campaña no tiene meta ni indicador de medición (`campaign_without_goal`) | C-22 · Aniversário da rede: el plan no le fija meta ni indicador | — | — | — | `50-campanas/plano_de_marketing.xlsx` fila 7 |

## El resultado

**Tolerancia de la política sobre el presupuesto:** 5 %.

| Campaña | Presupuesto | Facturado | Inicio | Fin | Meta | Indicador |
|---|---|---|---|---|---|---|
| C-01 · Temporada de fim de ano | 1,000,000 | 1,080,000 | 2026-09-01 | 2026-10-31 | 5000 vendas | Vendas atribuídas |
| C-02 · Clientes recorrentes | 400,000 | 180,000 | 2026-09-15 | 2026-11-30 | — | — |
| C-03 · Lançamento da coleção | 600,000 | 250,000 | 2026-09-01 | 2026-10-15 | 3000 visitas à loja | Visitas à loja |
| C-04 · Marca | 300,000 | 0 | 2026-08-01 | 2026-12-31 | 2 milhões de impressões | Impressões |
| C-12 · Reativação | 150,000 | 0 | 2026-10-01 | 2026-11-30 | 800 clientes reativados | Clientes reativados |
| C-22 · Aniversário da rede | 250,000 | 0 | 2026-10-01 | 2026-11-15 | — | — |
| C-32 · Dia da família | 200,000 | 230,000 | 2026-09-01 | 2026-10-31 | 900 vendas | Vendas atribuídas |
| C-42 · Verão | 180,000 | 90,000 | 2026-08-01 | 2026-09-30 | 1000 visitas à loja | Visitas à loja |

Si se amplía un presupuesto o se cierra una campaña lo decide el área: aquí se dice cuál se pasó.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `50-campanas/notas_fiscais_de_midia.xlsx`
- `50-campanas/plano_de_marketing.xlsx`
- Fuentes técnicas: F-02 (families/criterio-cmo/FUENTES.es.md)

La corrida quedó registrada como `2026-11-25-budget-check-1`, con 10 hallazgos.

Los términos ya estaban aceptados (versión instalada 1.2.0). No hizo falta registrar la aceptación de José Francisco Ñáñez.