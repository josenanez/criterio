# /criterio-resilience:continuity-tests 

Las dos pruebas del calendario de continuidad de Banco de Honduras (sintetizado) no tienen ninguna ejecución registrada.

Los términos de la versión 1.6 ya estaban vigentes, así que no se registró ninguna aceptación nueva.

# Las pruebas de continuidad · Banco de Honduras (sintetizado) · periodo 2026-10

**Entidad:** Banco de Honduras (sintetizado) (9500000005) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Amparo, versión 2.1.0 · **Comando:** `continuity-tests`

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

La corrida quedó registrada como `2026-10-15-continuity-tests-1`, con 2 hallazgos. El reporte está en `estado-seguridad/9500000005-banco-de-honduras-sintetizado/resiliencia/2026-10/reporte-continuity-tests.md`. Lo que te mostré está guardado en `corridas/salida-continuity-tests.md`, en esa misma carpeta.

Hay que decidir quién ejecuta las dos pruebas. No ejecuté ninguna ni notifiqué a nadie.