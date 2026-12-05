# /criterio-changes:problem-check 

Los términos ya estaban vigentes y aceptados, así que no hizo falta registrar la aceptación.

# Los incidentes que se repiten · Banco del Istmo Sintético · periodo 2026-11

**Entidad:** Banco del Istmo Sintético (155612345-2-2019) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Fausto, versión 0.9.0 · **Comando:** `problem-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un servicio tiene incidentes repetidos en el periodo y ninguno ligado a un problema (`recurring_incidents_without_problem`) | S-04: 4 incidentes en 2026-11 (INC-700, INC-710, INC-720, INC-730) y ninguno ligado a un problema; la política pide uno desde 4 | — | — | — | `20-servicio/incidentes_2026-10.xlsx` filas 7, 8, 9 y 10 |

## El resultado

| Servicio | Incidentes del periodo | Ligados a un problema |
|---|---|---|
| S-04 | 4 | 0 |
| S-01 | 2 | 2 |
| S-02 | 2 | 0 |
| S-03 | 1 | 0 |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `20-servicio/incidentes_2026-10.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cto/FUENTES.es.md)

La salida quedó guardada en `estado-tecnologia/155612345-2-2019-banco-del-istmo-sintetico/corridas/salida-problem-check.md`. La corrida quedó registrada como `2026-11-25-problem-check-1`. El motor la cuenta con 13 hallazgos, y el reporte muestra una sola señal para atender.

El archivo se llama `incidentes_2026-10.xlsx`, pero el reporte cuenta sus incidentes dentro del periodo 2026-11. No verifiqué esa diferencia entre el nombre del archivo y el periodo.

Abrir el problema de S-04 lo decide el comité de cambios y el área de tecnología. Yo solo señalo que no existe.