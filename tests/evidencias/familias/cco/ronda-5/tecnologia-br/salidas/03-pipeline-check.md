# /criterio-sales:pipeline-check 

Los términos ya estaban vigentes (aceptados en la versión 1.5.0), así que no hubo que registrar ninguna aceptación nueva. El reporte del periodo 2026-11 lo escribió el motor y está en `estado-comercial/45678901000175-solucoes-digitais-do-tiete/comercial/2026-11/reporte-pipeline-check.md`. La corrida quedó registrada con el id `2026-11-05-pipeline-check-1`.

# El embudo contra su evidencia · Soluções Digitais do Tietê · periodo 2026-11

**Entidad:** Soluções Digitais do Tietê (45678901000175) · **Fecha de corte:** 2026-11-03 · **Procesado:** 2026-11-05 · **Agente:** Augusto, versión 1.5.0 · **Comando:** `pipeline-check`

## Lo que hay que atender

El motor marcó 16 señales, de tres tipos:

- **8 oportunidades sin el documento que exige su etapa.**
- **4 con la fecha de cierre corrida 3 veces.** La de OPP-2707 está entre las 8 de arriba.
- **4 sin actividad en 54 a 61 días.**

| # | Señal | Qué | Monto | Días | Cita |
|---|---|---|---|---|---|
| 1 | `stage_without_evidence` | OPP-2703 · Fornecimento anual: en «Compromisso», la ficha no tiene la propuesta ni la orden de compra | 1.250.000,00 | — | `10-crm/oportunidades-2026-11-03.csv` fila 4 |
| 2 | `stage_without_evidence` | OPP-2707 · Implementação por fases: en «Negociação», falta la propuesta | 550.000,00 | — | `10-crm/oportunidades-2026-11-03.csv` fila 8 |
| 3 | `stage_without_evidence` | OPP-2730 · Cotação especial 30: en «Negociação», falta la propuesta | 550.000,00 | — | `10-crm/oportunidades-2026-11-03.csv` fila 19 |
| 4 | `stage_without_evidence` | OPP-2722 · Pedido-quadro 22: en «Compromisso», faltan la propuesta y la orden de compra | 500.000,00 | — | `10-crm/oportunidades-2026-11-03.csv` fila 11 |
| 5 | `stage_without_evidence` | OPP-2729 · Cotação especial 29: en «Negociação», falta la propuesta | 500.000,00 | — | `10-crm/oportunidades-2026-11-03.csv` fila 18 |
| 6 | `stage_without_evidence` | OPP-2704 · Serviço de suporte: en «Proposta», falta la propuesta | 450.000,00 | — | `10-crm/oportunidades-2026-11-03.csv` fila 5 |
| 7 | `stage_without_evidence` | OPP-2721 · Pedido-quadro 21: en «Compromisso», faltan la propuesta y la orden de compra | 450.000,00 | — | `10-crm/oportunidades-2026-11-03.csv` fila 10 |
| 8 | `stage_without_evidence` | OPP-2720 · Pedido-quadro 20: en «Compromisso», faltan la propuesta y la orden de compra | 400.000,00 | — | `10-crm/oportunidades-2026-11-03.csv` fila 9 |
| 9 | `close_date_slipped` | OPP-2707 · Implementação por fases: la fecha de cierre se corrió 3 veces, de 2026-10-31 a 2026-12-18 | 550.000,00 | — | `10-crm/historico-2026-11-03.csv` filas 2, 3 y 4 |
| 10 | `stalled_opportunity` | OPP-2723 · Prospecção 23: en «Qualificação», sin actividad desde el 2026-09-05 | 400.000,00 | 61 | `10-crm/oportunidades-2026-11-03.csv` fila 12 |
| 11 | `close_date_slipped` | OPP-2726 · Renovação anual 26: la fecha de cierre se corrió 3 veces, de 2026-11-08 a 2026-12-20 | 400.000,00 | — | `10-crm/historico-2026-11-03.csv` filas 5, 6 y 7 |
| 12 | `stalled_opportunity` | OPP-2705 · Ampliação de contrato: en «Qualificação», sin actividad desde el 2026-09-12 | 350.000,00 | 54 | `10-crm/oportunidades-2026-11-03.csv` fila 6 |
| 13 | `close_date_slipped` | OPP-2728 · Renovação anual 28: la fecha de cierre se corrió 3 veces, de 2026-11-08 a 2026-12-20 | 350.000,00 | — | `10-crm/historico-2026-11-03.csv` filas 11, 12 y 13 |
| 14 | `stalled_opportunity` | OPP-2725 · Prospecção 25: en «Qualificação», sin actividad desde el 2026-09-05 | 300.000,00 | 61 | `10-crm/oportunidades-2026-11-03.csv` fila 14 |
| 15 | `close_date_slipped` | OPP-2727 · Renovação anual 27: la fecha de cierre se corrió 3 veces, de 2026-11-08 a 2026-12-20 | 300.000,00 | — | `10-crm/historico-2026-11-03.csv` filas 8, 9 y 10 |
| 16 | `stalled_opportunity` | OPP-2724 · Prospecção 24: en «Qualificação», sin actividad desde el 2026-09-05 | 250.000,00 | 61 | `10-crm/oportunidades-2026-11-03.csv` fila 13 |

## El resultado

| Oportunidad | Etapa | Monto | Cierre | Falta | Días sin actividad | Veces corrido |
|---|---|---|---|---|---|---|
| OPP-2701 · Renovação de licenças | Ganha | 600.000,00 | 2026-10-10 | propuesta, orden compra | 26 | 0 |
| OPP-2702 · Projeto de expansão | Ganha | 900.000,00 | 2026-10-22 | propuesta, orden compra | 14 | 0 |
| OPP-2703 · Fornecimento anual | Compromisso | 1.250.000,00 | 2026-11-20 | propuesta, orden compra | 6 | 0 |
| OPP-2704 · Serviço de suporte | Proposta | 450.000,00 | 2026-12-15 | propuesta | 7 | 0 |
| OPP-2705 · Ampliação de contrato | Qualificação | 350.000,00 | 2026-12-20 | — | 54 | 0 |
| OPP-2707 · Implementação por fases | Negociação | 550.000,00 | 2026-12-18 | propuesta | 5 | 3 |
| OPP-2720 · Pedido-quadro 20 | Compromisso | 400.000,00 | 2026-12-12 | propuesta, orden compra | 6 | 0 |
| OPP-2721 · Pedido-quadro 21 | Compromisso | 450.000,00 | 2026-12-12 | propuesta, orden compra | 6 | 0 |
| OPP-2722 · Pedido-quadro 22 | Compromisso | 500.000,00 | 2026-12-12 | propuesta, orden compra | 6 | 0 |
| OPP-2723 · Prospecção 23 | Qualificação | 400.000,00 | 2026-12-18 | — | 61 | 0 |
| OPP-2724 · Prospecção 24 | Qualificação | 250.000,00 | 2026-12-18 | — | 61 | 0 |
| OPP-2725 · Prospecção 25 | Qualificação | 300.000,00 | 2026-12-18 | — | 61 | 0 |
| OPP-2726 · Renovação anual 26 | Qualificação | 400.000,00 | 2026-12-20 | — | 5 | 3 |
| OPP-2727 · Renovação anual 27 | Qualificação | 300.000,00 | 2026-12-20 | — | 5 | 3 |
| OPP-2728 · Renovação anual 28 | Qualificação | 350.000,00 | 2026-12-20 | — | 5 | 3 |
| OPP-2729 · Cotação especial 29 | Negociação | 500.000,00 | 2026-12-10 | propuesta | 7 | 0 |
| OPP-2730 · Cotação especial 30 | Negociação | 550.000,00 | 2026-12-10 | propuesta | 7 | 0 |
| OPP-2731 · Venda direta 31 | Ganha | 150.000,00 | 2026-10-06 | propuesta, orden compra | 30 | 0 |
| OPP-2732 · Venda direta 32 | Ganha | 200.000,00 | 2026-10-07 | propuesta, orden compra | 29 | 0 |

Sin calificar a quien lleva cada oportunidad: la señal es de la oportunidad, no de la persona.

## Lo que no se pudo procesar

- `20-comite/`: la ficha no trae el pronóstico comprometido de 2026-11: sin él no se compara

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `10-crm/historico-2026-11-03.csv`
- `10-crm/oportunidades-2026-11-03.csv`
- Fuentes técnicas: F-02 (families/criterio-cco/FUENTES.es.md)

---

Dos aclaraciones sobre lo que guardé:

- El archivo `corridas/salida-pipeline-check.md` lleva delante una frase sobre los términos, que es lo único que cambia respecto del reporte del motor. La presentación de arriba la resumí, con el mismo contenido que el reporte.
- El motor registró 14 hallazgos y la tabla muestra 16 señales. No sé a qué se debe la diferencia. Puede ser que el conteo del registro agrupe distinto, pero eso no lo comprobé.