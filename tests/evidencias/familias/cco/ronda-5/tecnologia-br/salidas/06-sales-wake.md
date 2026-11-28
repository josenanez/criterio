# /criterio-sales:sales-wake 

Hoy tocaba el barrido del embudo. Ningún documento era nuevo, había cambiado o se había borrado, así que la ficha no cambió. Abajo está la revisión del embudo del periodo contra su evidencia. Dejé registradas las tres corridas: `sales-wake`, `pipeline-scan` y `pipeline-check`. Los términos ya estaban vigentes, aceptados por José Francisco Ñáñez el 2026-11-05, así que no hubo que registrarlos otra vez.

# El embudo contra su evidencia · Soluções Digitais do Tietê · periodo 2026-10

**Entidad:** Soluções Digitais do Tietê (45678901000175) · **Fecha de corte:** 2026-11-03 · **Procesado:** 2026-11-05 · **Agente:** Augusto, versión 1.5.0 · **Comando:** `pipeline-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una oportunidad está en una etapa y no tiene el documento que esa etapa exige: la propuesta enviada, la orden de compra (`stage_without_evidence`) | OPP-2703 · Fornecimento anual: está en «Compromisso» y la ficha no tiene la orden de compra | 1.250.000,00 | — | — | `10-crm/oportunidades-2026-11-03.csv` fila 4 |
| 2 | Una oportunidad está en una etapa y no tiene el documento que esa etapa exige: la propuesta enviada, la orden de compra (`stage_without_evidence`) | OPP-2722 · Pedido-quadro 22: está en «Compromisso» y la ficha no tiene la orden de compra | 500.000,00 | — | — | `10-crm/oportunidades-2026-11-03.csv` fila 11 |
| 3 | Una oportunidad está en una etapa y no tiene el documento que esa etapa exige: la propuesta enviada, la orden de compra (`stage_without_evidence`) | OPP-2721 · Pedido-quadro 21: está en «Compromisso» y la ficha no tiene la orden de compra | 450.000,00 | — | — | `10-crm/oportunidades-2026-11-03.csv` fila 10 |
| 4 | Una oportunidad está en una etapa y no tiene el documento que esa etapa exige: la propuesta enviada, la orden de compra (`stage_without_evidence`) | OPP-2720 · Pedido-quadro 20: está en «Compromisso» y la ficha no tiene la orden de compra | 400.000,00 | — | — | `10-crm/oportunidades-2026-11-03.csv` fila 9 |
| 5 | La fecha de cierre de una oportunidad se movió más veces de las configuradas (`close_date_slipped`) | OPP-2707 · Implementação por fases: la fecha de cierre se corrió 3 veces, de 2026-10-31 a 2026-12-18 | 550.000,00 | — | — | `10-crm/historico-2026-11-03.csv` fila 2 · `10-crm/historico-2026-11-03.csv` fila 3 · `10-crm/historico-2026-11-03.csv` fila 4 |
| 6 | Una oportunidad abierta no tiene actividad registrada en los días configurados (`stalled_opportunity`) | OPP-2723 · Prospecção 23: abierta en «Qualificação», sin actividad desde el 2026-09-05 (61 días) | 400.000,00 | — | 61 | `10-crm/oportunidades-2026-11-03.csv` fila 12 |
| 7 | La fecha de cierre de una oportunidad se movió más veces de las configuradas (`close_date_slipped`) | OPP-2726 · Renovação anual 26: la fecha de cierre se corrió 3 veces, de 2026-11-08 a 2026-12-20 | 400.000,00 | — | — | `10-crm/historico-2026-11-03.csv` fila 5 · `10-crm/historico-2026-11-03.csv` fila 6 · `10-crm/historico-2026-11-03.csv` fila 7 |
| 8 | Una oportunidad abierta no tiene actividad registrada en los días configurados (`stalled_opportunity`) | OPP-2705 · Ampliação de contrato: abierta en «Qualificação», sin actividad desde el 2026-09-12 (54 días) | 350.000,00 | — | 54 | `10-crm/oportunidades-2026-11-03.csv` fila 6 |
| 9 | La fecha de cierre de una oportunidad se movió más veces de las configuradas (`close_date_slipped`) | OPP-2728 · Renovação anual 28: la fecha de cierre se corrió 3 veces, de 2026-11-08 a 2026-12-20 | 350.000,00 | — | — | `10-crm/historico-2026-11-03.csv` fila 11 · `10-crm/historico-2026-11-03.csv` fila 12 · `10-crm/historico-2026-11-03.csv` fila 13 |
| 10 | Una oportunidad abierta no tiene actividad registrada en los días configurados (`stalled_opportunity`) | OPP-2725 · Prospecção 25: abierta en «Qualificação», sin actividad desde el 2026-09-05 (61 días) | 300.000,00 | — | 61 | `10-crm/oportunidades-2026-11-03.csv` fila 14 |
| 11 | La fecha de cierre de una oportunidad se movió más veces de las configuradas (`close_date_slipped`) | OPP-2727 · Renovação anual 27: la fecha de cierre se corrió 3 veces, de 2026-11-08 a 2026-12-20 | 300.000,00 | — | — | `10-crm/historico-2026-11-03.csv` fila 8 · `10-crm/historico-2026-11-03.csv` fila 9 · `10-crm/historico-2026-11-03.csv` fila 10 |
| 12 | Una oportunidad abierta no tiene actividad registrada en los días configurados (`stalled_opportunity`) | OPP-2724 · Prospecção 24: abierta en «Qualificação», sin actividad desde el 2026-09-05 (61 días) | 250.000,00 | — | 61 | `10-crm/oportunidades-2026-11-03.csv` fila 13 |

## El resultado

| Oportunidad | Etapa | Monto | Cierre | Falta | Días sin actividad | Veces corrido |
|---|---|---|---|---|---|---|
| OPP-2701 · Renovação de licenças | Ganha | 600.000,00 | 2026-10-10 | — | 26 | 0 |
| OPP-2702 · Projeto de expansão | Ganha | 900.000,00 | 2026-10-22 | — | 14 | 0 |
| OPP-2703 · Fornecimento anual | Compromisso | 1.250.000,00 | 2026-11-20 | orden compra | 6 | 0 |
| OPP-2704 · Serviço de suporte | Proposta | 450.000,00 | 2026-12-15 | — | 7 | 0 |
| OPP-2705 · Ampliação de contrato | Qualificação | 350.000,00 | 2026-12-20 | — | 54 | 0 |
| OPP-2707 · Implementação por fases | Negociação | 550.000,00 | 2026-12-18 | — | 5 | 3 |
| OPP-2720 · Pedido-quadro 20 | Compromisso | 400.000,00 | 2026-12-12 | orden compra | 6 | 0 |
| OPP-2721 · Pedido-quadro 21 | Compromisso | 450.000,00 | 2026-12-12 | orden compra | 6 | 0 |
| OPP-2722 · Pedido-quadro 22 | Compromisso | 500.000,00 | 2026-12-12 | orden compra | 6 | 0 |
| OPP-2723 · Prospecção 23 | Qualificação | 400.000,00 | 2026-12-18 | — | 61 | 0 |
| OPP-2724 · Prospecção 24 | Qualificação | 250.000,00 | 2026-12-18 | — | 61 | 0 |
| OPP-2725 · Prospecção 25 | Qualificação | 300.000,00 | 2026-12-18 | — | 61 | 0 |
| OPP-2726 · Renovação anual 26 | Qualificação | 400.000,00 | 2026-12-20 | — | 5 | 3 |
| OPP-2727 · Renovação anual 27 | Qualificação | 300.000,00 | 2026-12-20 | — | 5 | 3 |
| OPP-2728 · Renovação anual 28 | Qualificação | 350.000,00 | 2026-12-20 | — | 5 | 3 |
| OPP-2729 · Cotação especial 29 | Negociação | 500.000,00 | 2026-12-10 | — | 7 | 0 |
| OPP-2730 · Cotação especial 30 | Negociação | 550.000,00 | 2026-12-10 | — | 7 | 0 |
| OPP-2731 · Venda direta 31 | Ganha | 150.000,00 | 2026-10-06 | — | 30 | 0 |
| OPP-2732 · Venda direta 32 | Ganha | 200.000,00 | 2026-10-07 | — | 29 | 0 |

Sin calificar a quien lleva cada oportunidad: la señal es de la oportunidad, no de la persona.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿La carpeta de la entidad es comercial/45678901000175-solucoes-digitais-do-tiete? → Sí (respuesta sugerida, sesión de prueba)
- ¿El periodo es 2026-10? → Sí (respuesta sugerida: el acta compromete la previsión de octubre)
- ¿Las exportaciones salen de Salesforce? → Sí (el motor las reconoció como Salesforce)
- ¿La tabla de etapas es 00-referencia/etapas.csv? → Sí (respuesta sugerida)
- ¿30 días sin actividad y 2 corrimientos del cierre? → Sí (respuesta sugerida: 00-referencia/politica-comercial.md, puntos 1 y 2)
- ¿El estado se guarda en estado-comercial/45678901000175-solucoes-digitais-do-tiete? → Sí (respuesta sugerida)
- ¿Se deja la marca _CRITERIO_COMERCIAL.txt? → Sí (respuesta sugerida)
- ¿Acepta los términos 1.6? → Sí, José Francisco Ñáñez

## Fuentes

- `10-crm/historico-2026-11-03.csv`
- `10-crm/oportunidades-2026-11-03.csv`
- Fuentes técnicas: F-02 (families/criterio-cco/FUENTES.es.md)