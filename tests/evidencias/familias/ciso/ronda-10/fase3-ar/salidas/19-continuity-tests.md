# /criterio-resilience:continuity-tests 

Los términos están vigentes (versión 1.6, aceptada con la 2.2.0), así que no hizo falta registrar ninguna aceptación. Ninguna de las dos pruebas del calendario tiene un registro de ejecución.

# Las pruebas de continuidad · Banco de Argentina (sintetizado) · periodo 2026-10

**Entidad:** Banco de Argentina (sintetizado) (9100000001) · **Fecha de corte:** 2026-10-15 · **Agente:** Amparo, versión 2.2.0 · **Comando:** `continuity-tests`

## Lo que hay que atender

| # | Señal | Qué | Responsable | Cita |
|---|---|---|---|---|
| 1 | `continuity_test_overdue` | Conmutación Sitio Alterno Core: ninguna prueba registrada. El calendario pide una cada 366 días. | Continuidad | `00-referencia/calendario-continuidad_2026-09-30.xlsx` fila 2 |
| 2 | `restore_test_overdue` | Restauración Base Datos Clientes: ninguna prueba registrada. El calendario pide una cada 183 días. | Operaciones TI | `00-referencia/calendario-continuidad_2026-09-30.xlsx` fila 3 |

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

La corrida quedó registrada como `2026-10-15-continuity-tests-1`, con 2 hallazgos. Lo que se mostró está en `estado-seguridad/9100000001-banco-de-argentina-sintetizado/corridas/salida-continuity-tests.md`. Si hay que hacer las pruebas, lo decide y lo ejecuta una persona.