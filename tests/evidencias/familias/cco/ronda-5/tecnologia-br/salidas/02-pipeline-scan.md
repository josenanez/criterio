# /criterio-sales:pipeline-scan 

Los términos están vigentes (aceptados por José Francisco Ñáñez el 2026-11-05). El inventario marca todos los archivos como nuevos porque no había una corrida anterior de `pipeline-scan` con la que compararlos. Los documentos de `30-evidencia/` y el acta del comité ya estaban en la ficha de 2026-10 y coinciden con su texto, así que no se agregó nada. Los correos y teléfonos de contacto que traen las propuestas no se pasaron a la ficha.

# Qué cambió en el embudo · Soluções Digitais do Tietê · periodo 2026-10

**Entidad:** Soluções Digitais do Tietê (45678901000175) · **Fecha de corte:** 2026-11-03 · **Procesado:** 2026-11-05 · **Agente:** Augusto, versión 1.5.0 · **Comando:** `pipeline-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Lo comprometido supera lo que suman las oportunidades con evidencia, ponderadas por su etapa, más de la tolerancia configurada (`forecast_unsupported`) | 2026-10: se comprometieron 2.775.000,00 y lo cerrado más lo ponderado con evidencia suma 1.850.000,00; la tolerancia es 10 % | 925.000,00 | — | — | `20-comite/ata-comite-comercial-2026-10-02.docx, «Previsão de outubro»` · `10-crm/oportunidades-2026-11-03.csv` |
| 2 | Una oportunidad está en una etapa y no tiene el documento que esa etapa exige: la propuesta enviada, la orden de compra (`stage_without_evidence`) | OPP-2703 · Fornecimento anual: está en «Compromisso» y la ficha no tiene la orden de compra | 1.250.000,00 | — | — | `10-crm/oportunidades-2026-11-03.csv` fila 4 |
| 3 | Lo cerrado al corte se aparta de la meta del periodo, prorrateada por los días transcurridos, más del umbral (`target_vs_closed`) | 2026-10: cerrado 1.850.000,00 contra 2.590.000,00 esperado al corte (100 % del periodo de una meta de 2.590.000,00): -28,6 % | -740.000,00 | — | — | `00-referencia/metas.csv` fila 3 |
| 4 | Una oportunidad está en una etapa y no tiene el documento que esa etapa exige: la propuesta enviada, la orden de compra (`stage_without_evidence`) | OPP-2722 · Pedido-quadro 22: está en «Compromisso» y la ficha no tiene la orden de compra | 500.000,00 | — | — | `10-crm/oportunidades-2026-11-03.csv` fila 11 |
| 5 | Una oportunidad está en una etapa y no tiene el documento que esa etapa exige: la propuesta enviada, la orden de compra (`stage_without_evidence`) | OPP-2721 · Pedido-quadro 21: está en «Compromisso» y la ficha no tiene la orden de compra | 450.000,00 | — | — | `10-crm/oportunidades-2026-11-03.csv` fila 10 |
| 6 | Una oportunidad está en una etapa y no tiene el documento que esa etapa exige: la propuesta enviada, la orden de compra (`stage_without_evidence`) | OPP-2720 · Pedido-quadro 20: está en «Compromisso» y la ficha no tiene la orden de compra | 400.000,00 | — | — | `10-crm/oportunidades-2026-11-03.csv` fila 9 |
| 7 | La fecha de cierre de una oportunidad se movió más veces de las configuradas (`close_date_slipped`) | OPP-2707 · Implementação por fases: la fecha de cierre se corrió 3 veces, de 2026-10-31 a 2026-12-18 | 550.000,00 | — | — | `10-crm/historico-2026-11-03.csv` fila 2 · fila 3 · fila 4 |
| 8 | Una oportunidad abierta no tiene actividad registrada en los días configurados (`stalled_opportunity`) | OPP-2723 · Prospecção 23: abierta en «Qualificação», sin actividad desde el 2026-09-05 (61 días) | 400.000,00 | — | 61 | `10-crm/oportunidades-2026-11-03.csv` fila 12 |
| 9 | La fecha de cierre de una oportunidad se movió más veces de las configuradas (`close_date_slipped`) | OPP-2726 · Renovação anual 26: la fecha de cierre se corrió 3 veces, de 2026-11-08 a 2026-12-20 | 400.000,00 | — | — | `10-crm/historico-2026-11-03.csv` fila 5 · fila 6 · fila 7 |
| 10 | Una oportunidad abierta no tiene actividad registrada en los días configurados (`stalled_opportunity`) | OPP-2705 · Ampliação de contrato: abierta en «Qualificação», sin actividad desde el 2026-09-12 (54 días) | 350.000,00 | — | 54 | `10-crm/oportunidades-2026-11-03.csv` fila 6 |
| 11 | La fecha de cierre de una oportunidad se movió más veces de las configuradas (`close_date_slipped`) | OPP-2728 · Renovação anual 28: la fecha de cierre se corrió 3 veces, de 2026-11-08 a 2026-12-20 | 350.000,00 | — | — | `10-crm/historico-2026-11-03.csv` fila 11 · fila 12 · fila 13 |
| 12 | Una oportunidad abierta no tiene actividad registrada en los días configurados (`stalled_opportunity`) | OPP-2725 · Prospecção 25: abierta en «Qualificação», sin actividad desde el 2026-09-05 (61 días) | 300.000,00 | — | 61 | `10-crm/oportunidades-2026-11-03.csv` fila 14 |
| 13 | La fecha de cierre de una oportunidad se movió más veces de las configuradas (`close_date_slipped`) | OPP-2727 · Renovação anual 27: la fecha de cierre se corrió 3 veces, de 2026-11-08 a 2026-12-20 | 300.000,00 | — | — | `10-crm/historico-2026-11-03.csv` fila 8 · fila 9 · fila 10 |
| 14 | Una oportunidad abierta no tiene actividad registrada en los días configurados (`stalled_opportunity`) | OPP-2724 · Prospecção 24: abierta en «Qualificação», sin actividad desde el 2026-09-05 (61 días) | 250.000,00 | — | 61 | `10-crm/oportunidades-2026-11-03.csv` fila 13 |

## El resultado

| Exportación | Fecha | Formato | Oportunidades |
|---|---|---|---|
| `10-crm/oportunidades-2026-10-01.csv` | 2026-10-01 | salesforce | 20 |
| `10-crm/oportunidades-2026-10-16.csv` | 2026-10-16 | salesforce | 20 |
| `10-crm/oportunidades-2026-11-03.csv` | 2026-11-03 | salesforce | 20 |

**Desde la exportación anterior:** 0 nuevas, 1 ganadas, 1 perdidas, 1 cambios de etapa, 0 de monto y 6 de fecha de cierre. **Evidencia en la ficha:** 16 documentos.

- **Etapa:** OPP-2703: Negociação → Compromisso
- **Fecha de cierre:** OPP-2704: 2026-12-10 → 2026-12-15; OPP-2706: 2026-10-30 → 2026-10-28; OPP-2707: 2026-11-30 → 2026-12-18; OPP-2726: 2026-12-01 → 2026-12-20; OPP-2727: 2026-12-01 → 2026-12-20; OPP-2728: 2026-12-01 → 2026-12-20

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

- `00-referencia/metas.csv`
- `10-crm/historico-2026-11-03.csv`
- `10-crm/oportunidades-2026-11-03.csv`
- `20-comite/ata-comite-comercial-2026-10-02.docx, «Previsão de outubro»`
- Fuentes técnicas: F-02 (families/criterio-cco/FUENTES.es.md)

---

La corrida quedó registrada como `2026-11-05-pipeline-scan-1`, con 14 hallazgos. Lo que se mostró arriba se guardó en `estado-comercial/45678901000175-solucoes-digitais-do-tiete/corridas/salida-pipeline-scan.md`.