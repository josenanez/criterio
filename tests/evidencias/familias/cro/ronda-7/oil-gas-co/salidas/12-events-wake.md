# /criterio-risk-events:events-wake 

Hoy tocaba `events-scan` por la revisión semanal. No había peticiones. No llegó ningún documento nuevo ni cambiado desde la corrida anterior. La ficha del periodo 2026-10 ya tenía la única acción que acuerda el acta del comité, la de KRI-06. Sobre KRI-01 el acta solo dice que subió y que se revisará en la próxima sesión, así que no cuenta como acción.

Al principio calculé por error el periodo 2026-11, que no es el de la configuración, y eso reescribió `eventos/2026-11/resultados.json`. Luego calculé el periodo correcto, 2026-10, y el reporte de abajo es de ese periodo.

# Qué cambió en los eventos · Petrolera de los Llanos Orientales Sintética · periodo 2026-10

**Entidad:** Petrolera de los Llanos Orientales Sintética (900555934) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Casandra, versión 1.5.0 · **Comando:** `events-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un indicador clave está en su umbral de alerta o de límite y no tiene acción registrada (`kri_alert_without_action`) | KRI-01 · Válvulas ilícitas detectadas por cada 100 km de oleoducto: dio 52 en 2026-10, en su zona de alerta (40), y no hay una acción registrada en la tabla de acciones ni en un acta | — | Operaciones | — | `00-marco/indicadores_clave.xlsx` fila 2 · `20-indicadores/valores_indicadores_2026-10.xlsx` fila 2 |
| 2 | Un indicador clave está en su umbral de alerta o de límite y no tiene acción registrada (`kri_alert_without_action`) | KRI-12 · Bloqueos de las comunidades por mes: dio 19 en 2026-10, en su zona de alerta (15), y no hay una acción registrada en la tabla de acciones ni en un acta | — | Asuntos corporativos | — | `00-marco/indicadores_clave.xlsx` fila 7 · `20-indicadores/valores_indicadores_2026-10.xlsx` fila 6 |
| 3 | El mismo tipo de evento se repite en el mismo proceso dentro de la ventana de la política (`loss_event_repeated`) | «Hurto de crudo» en Transporte por oleoducto: 2 eventos en los últimos 12 meses (EV-01, EV-02), del 2026-03-10 al 2026-08-02 | 40.600.000,00 | — | — | `30-eventos/base_de_eventos.xlsx` fila 2 · `30-eventos/base_de_eventos.xlsx` fila 3 |
| 4 | Un evento se registró después del plazo de la política desde que se descubrió (`loss_event_registered_late`) | EV-05 · Caída del SCADA de producción: se descubrió el 2026-07-01 y se registró el 2026-08-20; la política da 30 días | 31.000.000,00 | — | 20 | `30-eventos/base_de_eventos.xlsx` fila 6 |
| 5 | Un evento no corresponde a ningún riesgo de la matriz (`loss_event_risk_unmapped`) | EV-42 · Sanción por tratamiento de datos: el riesgo R-08 no está en la matriz | 12.000.000,00 | — | — | `30-eventos/base_de_eventos.xlsx` fila 14 · `00-marco/matriz_de_riesgos.xlsx` |
| 6 | Un evento no corresponde a ningún riesgo de la matriz (`loss_event_risk_unmapped`) | EV-04 · Multa ambiental: el riesgo R-09 no está en la matriz | 9.800.000,00 | — | — | `30-eventos/base_de_eventos.xlsx` fila 5 · `00-marco/matriz_de_riesgos.xlsx` |
| 7 | Un evento se registró después del plazo de la política desde que se descubrió (`loss_event_registered_late`) | EV-22 · Atentado contra el oleoducto: se descubrió el 2026-06-10 y se registró el 2026-07-25; la política da 30 días | 7.400.000,00 | — | 15 | `30-eventos/base_de_eventos.xlsx` fila 11 |
| 8 | El mismo tipo de evento se repite en el mismo proceso dentro de la ventana de la política (`loss_event_repeated`) | «Faltante de repuestos en el almacén» en Estaciones de bombeo: 2 eventos en los últimos 12 meses (EV-321, EV-322), del 2026-04-10 al 2026-09-05 | 5.000.000,00 | — | — | `30-eventos/base_de_eventos.xlsx` fila 12 · `30-eventos/base_de_eventos.xlsx` fila 13 |
| 9 | Un indicador clave no tiene valor en el periodo (`kri_not_reported`) | KRI-03 · Rotación del personal de operación de campo: no tiene valor en 2026-10 | — | Gerencia comercial | — | `00-marco/indicadores_clave.xlsx` fila 4 |
| 10 | Un indicador clave no tiene valor en el periodo (`kri_not_reported`) | KRI-22 · Producción diferida por pozo: no tiene valor en 2026-10 | — | Asuntos corporativos | — | `00-marco/indicadores_clave.xlsx` fila 8 |
| 11 | Un evento de pérdida no tiene causa, monto o proceso (`loss_event_incomplete`) | EV-03 · Error de facturación de regalías: la base no trae causa | 4.300.000,00 | — | — | `30-eventos/base_de_eventos.xlsx` fila 4 |
| 12 | Un evento de pérdida no tiene causa, monto o proceso (`loss_event_incomplete`) | EV-12 · Bomba averiada sin reporte: la base no trae monto | — | — | — | `30-eventos/base_de_eventos.xlsx` fila 10 |

## El resultado

**Indicadores clave de riesgo:** 7 · **En alerta o en su límite:** 4 · **Eventos en la base:** 13 · **Acciones tomadas de las actas:** 1.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-marco/indicadores_clave.xlsx`
- `00-marco/matriz_de_riesgos.xlsx`
- `20-indicadores/valores_indicadores_2026-10.xlsx`
- `30-eventos/base_de_eventos.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cro/FUENTES.es.md)

---

Dejé registradas las corridas `2026-11-25-events-scan-2` y `2026-11-25-events-wake-1`, las dos con el caso 2026-10.