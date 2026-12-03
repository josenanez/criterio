# /criterio-resilience:continuity-tests 

Los términos estaban vigentes (versión 1.6, aceptada con la 2.1.0), así que no hizo falta registrar una aceptación nueva. Ninguna de las dos pruebas del calendario tiene registro de haberse hecho.

# Las pruebas de continuidad · Banco de Guatemala (sintetizado) · periodo 2026-10

**Entidad:** Banco de Guatemala (sintetizado) (9200000002) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Amparo, versión 2.1.0 · **Comando:** `continuity-tests`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | La prueba del plan de continuidad o de recuperación pasó su fecha, o no hay ninguna (`continuity_test_overdue`) | Conmutación Sitio Alterno Core: ninguna prueba registrada; el calendario pide una cada 366 días | — | Continuidad | — | `00-referencia/calendario-continuidad_2026-09-30.xlsx` fila 2 |
| 2 | La prueba de restauración de un respaldo crítico pasó su fecha, o no hay ninguna (`restore_test_overdue`) | Restauración Base Datos Clientes: ninguna prueba registrada; el calendario pide una cada 183 días | — | Operaciones TI | — | `00-referencia/calendario-continuidad_2026-09-30.xlsx` fila 3 |

## El resultado

| Prueba | Tipo | Sistema | Cada | Última | Resultado | Tocaba |
|---|---|---|---|---|---|---|
| Conmutación Sitio Alterno Core | Recuperación (DRP) | Core Bancario Transaccional | 366 días | — | — | — |
| Restauración Base Datos Clientes | Restauración de respaldo | Core Bancario Transaccional | 183 días | — | — | — |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-referencia/calendario-continuidad_2026-09-30.xlsx`

La corrida quedó registrada como `2026-10-15-continuity-tests-1` con 2 hallazgos. El texto mostrado está en `corridas/salida-continuity-tests.md`, dentro de la carpeta de estado de la entidad.

Una persona debe decidir quién ejecuta cada prueba y cuándo. Yo no las ejecuto ni las programo.