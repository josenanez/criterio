# /criterio-risk-events:pattern-check 

Se repiten dos tipos de evento en el mismo proceso y dos eventos no están en la matriz; el reporte los detalla.

# Lo que se repite · Minera del Nordeste Antioqueño Sintética · periodo 2026-10

**Entidad:** Minera del Nordeste Antioqueño Sintética (900555476) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Casandra, versión 1.5.0 · **Comando:** `pattern-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | El mismo tipo de evento se repite en el mismo proceso dentro de la ventana de la política (`loss_event_repeated`) | «Hurto de concentrado» en Transporte de concentrado: 2 eventos en los últimos 12 meses (EV-01, EV-02), del 2026-03-10 al 2026-08-02 | 40.600.000,00 | — | — | `30-eventos/base_de_eventos.xlsx` filas 2 y 3 |
| 2 | Un evento no corresponde a ningún riesgo de la matriz (`loss_event_risk_unmapped`) | EV-42 · Sanción por tratamiento de datos: el riesgo R-08 no está en la matriz | 12.000.000,00 | — | — | `30-eventos/base_de_eventos.xlsx` fila 14 · `00-marco/matriz_de_riesgos.xlsx` |
| 3 | Un evento no corresponde a ningún riesgo de la matriz (`loss_event_risk_unmapped`) | EV-04 · Multa ambiental: el riesgo R-09 no está en la matriz | 9.800.000,00 | — | — | `30-eventos/base_de_eventos.xlsx` fila 5 · `00-marco/matriz_de_riesgos.xlsx` |
| 4 | El mismo tipo de evento se repite en el mismo proceso dentro de la ventana de la política (`loss_event_repeated`) | «Faltante de reactivos en el almacén» en Planta de beneficio: 2 eventos en los últimos 12 meses (EV-321, EV-322), del 2026-04-10 al 2026-09-05 | 5.000.000,00 | — | — | `30-eventos/base_de_eventos.xlsx` filas 12 y 13 |

## El resultado

| Proceso | Tipo de evento | Eventos en 12 meses | Monto |
|---|---|---|---|
| Planta de beneficio | Faltante de reactivos en el almacén | EV-321, EV-322 | 5,000,000 |
| Transporte de concentrado | Hurto de concentrado | EV-01, EV-02 | 40,600,000 |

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

---

Notas de la corrida:
- Los términos (versión 1.6) ya estaban vigentes y aceptados por José Francisco Ñáñez el 2026-11-25, así que no hubo que registrar nada.
- El periodo 2026-10 salió de la configuración, y pasé `--today 2026-11-25` al motor en cada llamada que lo acepta.
- La corrida quedó registrada como `2026-11-25-pattern-check-1`. Lo mostrado está en `estado-riesgos/900555476-minera-del-nordeste-antioqueno-sintetica/corridas/salida-pattern-check.md`.
- Para ahorrar espacio, en la columna «Cita» de las filas 1 y 4 junté las dos citas en una («filas 2 y 3», «filas 12 y 13»). El archivo guardado conserva el texto exacto del motor, con las citas separadas.