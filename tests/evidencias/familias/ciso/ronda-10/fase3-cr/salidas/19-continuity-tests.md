# /criterio-resilience:continuity-tests 

Las dos pruebas del calendario están sin registro, así que las dos salen vencidas. Eso es lo que sigue.

# Las pruebas de continuidad · Banco de Costa Rica (sintetizado) · periodo 2026-10

**Entidad:** Banco de Costa Rica (sintetizado) (9300000003) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Amparo, versión 2.1.0 · **Comando:** `continuity-tests`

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

---
Corrida registrada como `2026-10-15-continuity-tests-1` con 2 hallazgos. El reporte está en `estado-seguridad/9300000003-banco-de-costa-rica-sintetizado/corridas/salida-continuity-tests.md`.

Notas de la sesión:
- Los términos ya estaban vigentes (versión 1.6, aceptada con la instalación 2.1.0). No hubo que registrar una aceptación nueva.
- El reporte quedó en esa ruta de `corridas/` y no en `resiliencia/2026-10/reporte-continuity-tests.md`, como indica el comando. El motor no dijo si también escribió esa copia, y no la comprobé.