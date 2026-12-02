# /criterio-finance:bank-reconcile 

Conciliación de las dos cuentas del periodo 2026-09: una partida abierta (consignación en tránsito) y la diferencia sin explicar en cero.

Los términos ya estaban vigentes (versión 1.6, aceptados por José Francisco Ñáñez el 2026-10-06), así que no hubo que registrar nada.

# Conciliación bancaria · Gas Natural del Cusco (sintética) · periodo 2026-09

**Entidad:** Gas Natural del Cusco (sintética) (20770000018) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Clara, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `bank-reconcile`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Hay movimientos del extracto sin su registro, o registros sin su movimiento (`bank_unreconciled`) | andino-17901: consignación en tránsito del 2026-09-30 por 25,075.00 (F001-00000107) | 25,075.00 | — | 0 | `2026-09/20-bancos/andino-17901/auxiliar-libros.csv` fila 17 |

## El resultado

| Cuenta | Saldo según banco | Consignaciones en tránsito | Cheques pendientes | Notas crédito sin registrar | Notas débito sin registrar | Saldo según libros | Diferencia sin explicar |
|---|---|---|---|---|---|---|---|
| andino-17901 | 14,249.00 | 25,075.00 | 0.00 | 0.00 | 0.00 | 39,324.00 | 0.00 |
| pacifico-17902 | 150,000.00 | 0.00 | 0.00 | 0.00 | 0.00 | 150,000.00 | 0.00 |

**andino-17901 · partidas abiertas por antigüedad**

| Fecha | Clase | Referencia | Valor | Días | Tramo |
|---|---|---|---|---|---|
| 2026-09-30 | consignación en tránsito | F001-00000107 | 25,075.00 | 0 | 0-30 |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Cuál es la carpeta de la entidad? → La única candidata: finanzas/20770000018-gas-natural-del-cusco-sintetica
- ¿Cuál es la entidad? → Gas Natural del Cusco (sintética), RUC 20770000018, Perú, PEN
- ¿Cuál es el marco contable? → NIIF, versión 2024 oficializada por el Consejo Normativo de Contabilidad (Res. 002-2024-EF/30, F-15); ningún documento de la carpeta lo dice, se tomó la respuesta sugerida
- ¿Cuál es el periodo que se está cerrando? → 2026-09, el último con 10-contabilidad/
- ¿Qué cuentas cruzan las facturas? → Ventas 4135; compras 5135, 5145, 5195; IGV generado y descontable 2408, las que sostienen las facturas del periodo
- ¿Qué cuentas se concilian y qué cuentas bancarias se esperan? → 1305 y 2205, con auxiliar en 2026-08 y 2026-09; bancos andino-17901 y pacifico-17902
- ¿Qué checklist se usa? → El de la organización, 00-referencia/checklist-cierre.csv
- ¿Quién aprueba el cierre y qué festivos hay? → Sofía León (Contraloría, tarea C-09 del checklist); festivos: no sé
- ¿Dónde se guarda el estado? → estado-finanzas/20770000018
- ¿Acepta los términos? → Sí, José Francisco Ñáñez, versión de términos 1.6, 2026-10-06
- ¿Se deja la marca _CRITERIO_FINANZAS.txt? → Sí

## Fuentes

- `2026-09/20-bancos/andino-17901/auxiliar-libros.csv`

---
La salida quedó en `corridas/salida-bank-reconcile.md` y la corrida se registró como `2026-10-06-bank-reconcile-1`. El reporte del motor está en `cierre/2026-09/reporte-bank-reconcile.md`.