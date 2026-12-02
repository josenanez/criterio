# /criterio-finance:bank-reconcile 

Conciliadas las 2 cuentas del periodo 2026-09. Hay una partida abierta con más de 90 días, y la diferencia sin explicar es cero en ambas cuentas.

# Conciliación bancaria · Constructora del Paraná (sintética) · periodo 2026-09

**Entidad:** Constructora del Paraná (sintética) (30715660438) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Clara, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `bank-reconcile`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Hay movimientos del extracto sin su registro, o registros sin su movimiento (`bank_unreconciled`) | andino-15701: cheque pendiente de cobro del 2026-06-15 por -7.500.000,00 (CH-0450) | -7.500.000,00 | — | 107 | `2026-09/20-bancos/andino-15701/auxiliar-libros.csv` fila 2 |
| 2 | Una partida conciliatoria lleva más días de los configurados (`reconciling_item_aged`) | andino-15701: cheque pendiente de cobro lleva 107 días (CH-0450) | -7.500.000,00 | — | 107 | `2026-09/20-bancos/andino-15701/auxiliar-libros.csv` fila 2 |

## El resultado

| Cuenta | Saldo según banco | Consignaciones en tránsito | Cheques pendientes | Notas crédito sin registrar | Notas débito sin registrar | Saldo según libros | Diferencia sin explicar |
|---|---|---|---|---|---|---|---|
| andino-15701 | 17.578.750,00 | 0,00 | -7.500.000,00 | 0,00 | 0,00 | 10.078.750,00 | 0,00 |
| pacifico-15702 | 75.000.000,00 | 0,00 | 0,00 | 0,00 | 0,00 | 75.000.000,00 | 0,00 |

**andino-15701 · partidas abiertas por antigüedad**

| Fecha | Clase | Referencia | Valor | Días | Tramo |
|---|---|---|---|---|---|
| 2026-06-15 | cheque pendiente de cobro | CH-0450 | -7.500.000,00 | 107 | más de 90 |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Cuál es la carpeta de la entidad? → finanzas/30715660438-constructora-del-parana-sintetica (única candidata)
- ¿Cuál es la entidad, su identificación, país y moneda? → Constructora del Paraná (sintética), CUIT 30715660438, Argentina, ARS
- ¿Qué marco contable aplica la entidad? → No sé: no consta en los documentos; por confirmar entre NIIF, NIIF para las PYMES o normas de la FACPCE (F-26)
- ¿Cuál es el periodo que se está cerrando? → 2026-09
- ¿Qué cuentas cruzan las facturas? → Ventas 4135; compras 5135, 5145, 5195; IVA generado 2408; IVA descontable 2408 (las que sostienen las facturas del periodo)
- ¿Qué cuentas se concilian contra auxiliar y qué cuentas bancarias se esperan? → 1305 y 2205; andino-15701 y pacifico-15702
- ¿Qué checklist se usa? → El de la organización: 00-referencia/checklist-cierre.xlsx
- ¿Quién aprueba el cierre y qué festivos hay? → Sofía León (C-09); festivos: no los tiene a mano
- ¿Dónde se guarda el estado? → estado-finanzas/30715660438-constructora-del-parana-sintetica
- ¿Acepta los términos 1.6? → Sí, José Francisco Ñáñez, 2026-10-06

## Fuentes

- `2026-09/20-bancos/andino-15701/auxiliar-libros.csv`

La corrida quedó registrada como `2026-10-06-bank-reconcile-1`. La salida está en `estado-finanzas/30715660438-constructora-del-parana-sintetica/corridas/salida-bank-reconcile.md`.