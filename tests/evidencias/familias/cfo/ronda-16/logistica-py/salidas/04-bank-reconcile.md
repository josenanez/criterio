# /criterio-finance:bank-reconcile 

Conciliación de septiembre 2026: dos cuentas, andino-16301 con dos partidas abiertas y pacifico-16302 sin ninguna. Los términos ya estaban vigentes (aceptados en la versión 1.8.0), así que no hubo que registrarlos de nuevo.

# Conciliación bancaria · Transportes del Chaco (sintéticos) · periodo 2026-09

**Entidad:** Transportes del Chaco (sintéticos) (88845274-8) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Clara, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `bank-reconcile`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Hay movimientos del extracto sin su registro, o registros sin su movimiento (`bank_unreconciled`) | andino-16301: consignación en tránsito del 2026-09-30 por 49.500.000,00 (001-001-0000107) | 49.500.000,00 | — | 0 | `2026-09/20-bancos/andino-16301/auxiliar-libros.xlsx` fila 16 |
| 2 | Hay movimientos del extracto sin su registro, o registros sin su movimiento (`bank_unreconciled`) | andino-16301: nota débito sin registrar del 2026-09-30 por -4.800.000,00 (sin referencia) | -4.800.000,00 | — | 0 | `2026-09/20-bancos/andino-16301/extracto.xlsx` fila 16 |

## El resultado

| Cuenta | Saldo según banco | Consignaciones en tránsito | Cheques pendientes | Notas crédito sin registrar | Notas débito sin registrar | Saldo según libros | Diferencia sin explicar |
|---|---|---|---|---|---|---|---|
| andino-16301 | -82.620.000,00 | 49.500.000,00 | 0,00 | 0,00 | -4.800.000,00 | -28.320.000,00 | 0,00 |
| pacifico-16302 | 360.000.000,00 | 0,00 | 0,00 | 0,00 | 0,00 | 360.000.000,00 | 0,00 |

**andino-16301 · partidas abiertas por antigüedad**

| Fecha | Clase | Referencia | Valor | Días | Tramo |
|---|---|---|---|---|---|
| 2026-09-30 | consignación en tránsito | 001-001-0000107 | 49.500.000,00 | 0 | 0-30 |
| 2026-09-30 | nota débito sin registrar | — | -4.800.000,00 | 0 | 0-30 |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Cuál es la carpeta de documentos de la entidad? → finanzas/88845274-8-transportes-del-chaco-sinteticos (la única candidata: tiene 00-referencia/ y 9 periodos)
- ¿Cuál es la entidad: nombre, identificación fiscal, país y moneda? → Transportes del Chaco (sintéticos), RUC 88845274-8, Paraguay, PYG (del nombre de la carpeta y del RUC emisor de las facturas emitidas)
- ¿Qué marco contable aplica la entidad? → Normas nacionales del Consejo de Contadores Públicos del Paraguay, para una entidad que no es financiera ni cotiza (FUENTES F-42)
- ¿Cuál es el periodo que se está cerrando? → 2026-09 (el último con 10-contabilidad/)
- ¿Qué cuentas cruzan las facturas? → Ventas 4135 (9 facturas), compras 5135 (3), 5145 (2) y 5195 (2), IVA generado 2408 (9) e IVA descontable 2408 (7), según el mayor
- ¿Qué cuentas se concilian contra auxiliar y qué cuentas bancarias se esperan cada mes? → 1305 clientes y 2205 proveedores (con auxiliar en 2026-08 y 2026-09); bancos andino-16301 y pacifico-16302
- ¿Qué checklist del cierre se usa? → El de la organización: 00-referencia/checklist-cierre.xlsx
- ¿Quién aprueba el cierre y qué festivos tiene el calendario? → Sofía León (Contraloría, tarea C-09 del checklist); festivos: no sé, ninguno en los documentos
- ¿Dónde guardo el estado? → estado-finanzas/88845274-8-transportes-del-chaco-sinteticos
- ¿Acepta los términos de esta versión? → Sí, José Francisco Ñáñez, 2026-10-06
- ¿Dejo el archivo _CRITERIO_FINANZAS.txt en la carpeta? → Sí

## Fuentes

- `2026-09/20-bancos/andino-16301/auxiliar-libros.xlsx`
- `2026-09/20-bancos/andino-16301/extracto.xlsx`

La salida quedó en `corridas/salida-bank-reconcile.md` y la corrida se registró como `2026-10-06-bank-reconcile-1`.