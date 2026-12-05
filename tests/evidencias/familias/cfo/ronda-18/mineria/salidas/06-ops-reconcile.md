# /criterio-finance:ops-reconcile 

Este periodo no trae la carpeta `70-operaciones/interfaces/`. No hay interfaces del core que cruzar contra lo contabilizado, y lo único que se concilió fue la cuenta puente 2905 contra su auxiliar. Los términos ya estaban vigentes (versión 1.6, aceptados por José Francisco Ñáñez el 2026-10-06).

# Conciliación operativa · Minera Cóndor · periodo 2026-09

**Entidad:** Minera Cóndor (0990054321001) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Clara, versión 1.9.0 · **Aprueba:** Sofía León · **Comando:** `ops-reconcile`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una partida de una cuenta puente o por aplicar lleva más días de los configurados (`suspense_item_aged`) | cuenta 2905: Consignación sin identificar del 2026-07-14 por 660.00 lleva 78 días | 660.00 | Marta Ríos | 78 | `2026-09/10-contabilidad/auxiliares/2905-por-aplicar.csv` fila 2 |

## El resultado

**Cuentas puente y por aplicar**

| Cuenta | Responsable | Partidas | Saldo | Más viejas que el plazo | 0–30 | 31–60 | 61–90 | Más de 90 |
|---|---|---|---|---|---|---|---|---|
| 2905 | Marta Ríos | 4 | 2,080.00 | 1 | 1,420.00 | 0.00 | 660.00 | 0.00 |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Cuál es la carpeta de la entidad? → finanzas/0990054321001-minera-condor (única candidata)
- ¿Nombre, país y moneda de la entidad? → Minera Cóndor, Ecuador (RUC 0990054321001 y facturas del SRI), USD; el nombre sale de la carpeta
- ¿Cuál es el marco contable? → NIIF según la Superintendencia de Compañías (F-06, F-08); si son completas o para las Pymes queda por confirmar
- ¿Qué periodo se cierra? → 2026-09, el último con 10-contabilidad
- ¿Qué cuentas cruzan las facturas? → ventas 4135; compras 5135, 5145, 5195; IVA generado y descontable 2408 (las que sostienen facturas)
- ¿Qué cuentas se concilian contra auxiliar y cuáles son puente? → 1305, 2205 y 2905 (con auxiliar en agosto o septiembre); puente: 2905; bancos andino-4101 y pacifico-4102
- ¿Checklist? → El de la organización (00-referencia/checklist-cierre.csv), sin aprobar hasta que una persona lo apruebe
- ¿Quién aprueba el cierre y qué festivos hay? → Sofía León (tarea C-09); festivos no informados, lista vacía
- ¿Marco la carpeta con _CRITERIO_FINANZAS.txt? → No: no se escribe nada dentro de los documentos sin un sí

## Fuentes

- `2026-09/10-contabilidad/auxiliares/2905-por-aplicar.csv`

La corrida quedó registrada como `2026-10-06-ops-reconcile-1`. La salida completa está en `estado-finanzas/0990054321001-minera-condor/corridas/salida-ops-reconcile.md`.