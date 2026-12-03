# /criterio-resilience:continuity-tests 

Los términos están vigentes (versión 1.6, aceptados con la instalación 2.1.0), así que corrí el reporte. Las dos pruebas del calendario están sin hacer. Ninguna tiene una sola prueba registrada.

# Las pruebas de continuidad · Banco de Paraguay (sintetizado) · periodo 2026-10

**Entidad:** Banco de Paraguay (sintetizado) (9400000004) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Amparo, versión 2.1.0 · **Comando:** `continuity-tests`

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

La corrida quedó registrada como `2026-10-15-continuity-tests-1`, con 2 hallazgos. El texto mostrado está guardado en `estado-seguridad/9400000004-banco-de-paraguay-sintetizado/corridas/salida-continuity-tests.md`.