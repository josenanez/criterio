# /criterio-finance:acquirer-check 

# Liquidaciones de adquirentes · Cooperativa Sierra Alta · periodo 2026-09

**Entidad:** Cooperativa Sierra Alta (1790012345001) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Clara, versión 1.9.0 · **Aprueba:** Sofía León · **Comando:** `acquirer-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | La conciliación de una cuenta no se actualizó en el periodo (`reconciliation_stale`) | pacifico-2302: falta el extracto del periodo | — | — | — | `2026-09/20-bancos/pacifico-2302/` |

## El resultado

No hay adquirentes en `70-operaciones/adquirentes/`.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Cuál es la entidad, su país y su moneda? → Cooperativa Sierra Alta, RUC 1790012345001, Ecuador, USD (carpeta y facturas del SRI)
- ¿Cuál es el marco contable? → NIIF (F-06; NIIF para las Pymes según F-08), por confirmar: una cooperativa la supervisa la SEPS, que no está en las fuentes
- ¿Cuál es el periodo que se está cerrando? → 2026-09
- ¿Qué cuentas cruzan las facturas? → ventas 4135; compras 5135, 5145, 5195; IVA generado y descontable 2408 (las que sostienen facturas, según el motor)
- ¿Qué cuentas se concilian contra auxiliar y qué bancos se esperan? → 1305, 2205 y 2905 (tienen auxiliar en 2026-09); bancos andino-2301 y pacifico-2302
- ¿Hay checklist? → Sí, 00-referencia/checklist-cierre.csv; sin aprobación registrada, queda como no aprobado
- ¿Quién aprueba el cierre y qué festivos hay? → Sofía León (C-09 del checklist); festivos: no encontrados en los documentos
- ¿Dónde se guarda el estado? → estado-finanzas/1790012345001-cooperativa-sierra-alta
- ¿Se deja la marca _CRITERIO_FINANZAS.txt en la carpeta? → No: sesión sin interfaz, sin sí explícito, no se escribe en los documentos
- ¿Se crea la tarea programada del reloj? → No: sin sí explícito; se corre a mano con /criterio-finance:finance-wake

## Fuentes

- `2026-09/20-bancos/pacifico-2302/`

---

Los términos (v1.6) ya estaban aceptados por José Francisco Ñáñez el 2026-10-06, así que no hizo falta registrarlos otra vez. El reporte está en `cierre/2026-09/reporte-acquirer-check.md`. La salida quedó en `corridas/salida-acquirer-check.md` y la corrida se registró como `2026-10-06-acquirer-check-1`.

No hay adquirentes en `70-operaciones/adquirentes/`, así que no hubo lotes, netos ni comisiones que revisar. Tampoco hay tarifa que pedir, porque no hay adquirente. El motor dejó una sola señal: falta el extracto de `pacifico-2302`.

El motor devolvió `hallazgos: 8` al registrar la corrida. El reporte solo muestra 1 señal, y no sé de dónde sale la diferencia.