# /criterio-risk-events:pattern-check 

Hay dos eventos repetidos en el mismo proceso y dos eventos que no están en la matriz de riesgos. Los términos (versión 1.6) ya estaban vigentes, aceptados en la 1.5.0, así que no registré una aceptación nueva.

Ese reporte es el que el motor escribió para Petrolera de los Llanos Orientales Sintética (900555934), periodo 2026-11, con fecha de corte 2026-11-25:

# Lo que se repite · Petrolera de los Llanos Orientales Sintética · periodo 2026-11

**Entidad:** Petrolera de los Llanos Orientales Sintética (900555934) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Casandra, versión 1.5.0 · **Comando:** `pattern-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | El mismo tipo de evento se repite en el mismo proceso dentro de la ventana de la política (`loss_event_repeated`) | «Hurto de crudo» en Transporte por oleoducto: 2 eventos en los últimos 12 meses (EV-01, EV-02), del 2026-03-10 al 2026-08-02 | 40.600.000,00 | — | — | `30-eventos/base_de_eventos.xlsx` fila 2 · `30-eventos/base_de_eventos.xlsx` fila 3 |
| 2 | Un evento no corresponde a ningún riesgo de la matriz (`loss_event_risk_unmapped`) | EV-42 · Sanción por tratamiento de datos: el riesgo R-08 no está en la matriz | 12.000.000,00 | — | — | `30-eventos/base_de_eventos.xlsx` fila 14 · `00-marco/matriz_de_riesgos.xlsx` |
| 3 | Un evento no corresponde a ningún riesgo de la matriz (`loss_event_risk_unmapped`) | EV-04 · Multa ambiental: el riesgo R-09 no está en la matriz | 9.800.000,00 | — | — | `30-eventos/base_de_eventos.xlsx` fila 5 · `00-marco/matriz_de_riesgos.xlsx` |
| 4 | El mismo tipo de evento se repite en el mismo proceso dentro de la ventana de la política (`loss_event_repeated`) | «Faltante de repuestos en el almacén» en Estaciones de bombeo: 2 eventos en los últimos 12 meses (EV-321, EV-322), del 2026-04-10 al 2026-09-05 | 5.000.000,00 | — | — | `30-eventos/base_de_eventos.xlsx` fila 12 · `30-eventos/base_de_eventos.xlsx` fila 13 |

## El resultado

| Proceso | Tipo de evento | Eventos en 12 meses | Monto |
|---|---|---|---|
| Estaciones de bombeo | Faltante de repuestos en el almacén | EV-321, EV-322 | 5,000,000 |
| Transporte por oleoducto | Hurto de crudo | EV-01, EV-02 | 40,600,000 |

**Eventos sin un riesgo de la matriz:** EV-04, EV-42.

Si un evento cambia la calificación de un riesgo lo decide el área de riesgos: aquí se dice qué se repite y qué no está en la matriz.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-marco/matriz_de_riesgos.xlsx`
- `30-eventos/base_de_eventos.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cro/FUENTES.es.md)

La corrida quedó registrada como `2026-11-25-pattern-check-1`. El texto mostrado está en `corridas/salida-pattern-check.md`, dentro de la carpeta de estado de la entidad.