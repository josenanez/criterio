# /criterio-finance:bank-reconcile 

Conciliación de septiembre 2026: las dos cuentas cierran con diferencia sin explicar en cero. Queda un cheque pendiente de cobro de más de 90 días.

El reporte completo, tal como lo escribió el motor:

# Conciliación bancaria · Generadora Eólica de Guanacaste (sintética) · periodo 2026-09

**Entidad:** Generadora Eólica de Guanacaste (sintética) (3101778341) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Clara, versión 1.8.0 · **Aprueba:** Sofía León

## Lo que hay que atender

| # | Señal | Qué | Monto | Días | Cita |
|---|---|---|---|---|---|
| 1 | Movimientos sin su registro (`bank_unreconciled`) | andino-16701: cheque pendiente de cobro del 2026-06-15 (CH-0450) | -2.700.000,00 | 107 | `auxiliar-libros.csv` fila 2 |
| 2 | Partida más antigua que lo configurado (`reconciling_item_aged`) | andino-16701: el mismo cheque lleva 107 días | -2.700.000,00 | 107 | `auxiliar-libros.csv` fila 2 |

## El resultado

| Cuenta | Saldo según banco | Cheques pendientes | Saldo según libros | Diferencia sin explicar |
|---|---|---|---|---|
| andino-16701 | 12.824.100,00 | -2.700.000,00 | 10.124.100,00 | 0,00 |
| pacifico-16702 | 27.000.000,00 | 0,00 | 27.000.000,00 | 0,00 |

Las consignaciones en tránsito y las notas crédito y débito sin registrar son 0,00 en ambas cuentas. En andino-16701, la única partida abierta es el cheque CH-0450, en el tramo de más de 90 días.

**Lo que no se pudo procesar:** todo lo que llegó se procesó.

**Preguntas del flujo y respuestas tomadas de los documentos:**
- El marco contable (NIIF PYMES o completas) no aparece en ningún documento, así que queda por confirmar.
- Los festivos no se tienen a mano.
- Los términos los aceptó José Francisco Ñáñez el 2026-10-06.

**Fuente:** `2026-09/20-bancos/andino-16701/auxiliar-libros.csv`

La corrida quedó registrada con el id `2026-10-06-bank-reconcile-1`. La salida está en `corridas/salida-bank-reconcile.md`, dentro de la carpeta de estado.

Hay dos desvíos del texto del comando:
- **Reporte:** arriba va un resumen del reporte, no el texto literal. El archivo `corridas/salida-bank-reconcile.md` sí tiene el reporte completo.
- **Periodo:** no venía en el argumento. Tomé 2026-09 de la configuración.