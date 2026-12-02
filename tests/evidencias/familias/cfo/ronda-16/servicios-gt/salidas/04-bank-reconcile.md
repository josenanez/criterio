# /criterio-finance:bank-reconcile 

Los términos están vigentes (versión 1.6, aceptados por José Francisco Ñáñez el 2026-10-06). Concilié septiembre de 2026, con dos cuentas y una partida abierta.

# Conciliación bancaria · Consultores del Pacífico Guatemalteco (sintéticos) · periodo 2026-09

**Entidad:** Consultores del Pacífico Guatemalteco (sintéticos) (71452362) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Clara, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `bank-reconcile`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Hay movimientos del extracto sin su registro, o registros sin su movimiento (`bank_unreconciled`) | andino-15101: nota débito sin registrar del 2026-09-30 por -3,600.00 (sin referencia) | -3,600.00 | — | 0 | `2026-09/20-bancos/andino-15101/extracto.csv` fila 17 |

## El resultado

| Cuenta | Saldo según banco | Consignaciones en tránsito | Cheques pendientes | Notas crédito sin registrar | Notas débito sin registrar | Saldo según libros | Diferencia sin explicar |
|---|---|---|---|---|---|---|---|
| andino-15101 | 67,258.80 | 0.00 | 0.00 | 0.00 | -3,600.00 | 70,858.80 | 0.00 |
| pacifico-15102 | 270,000.00 | 0.00 | 0.00 | 0.00 | 0.00 | 270,000.00 | 0.00 |

**andino-15101 · partidas abiertas por antigüedad**

| Fecha | Clase | Referencia | Valor | Días | Tramo |
|---|---|---|---|---|---|
| 2026-09-30 | nota débito sin registrar | — | -3,600.00 | 0 | 0-30 |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Es esta la carpeta de la entidad? → Sí: la única candidata, con 00-referencia/ y nueve periodos (sin respuesta; se tomó la sugerida)
- ¿Cuál es la entidad? → Consultores del Pacífico Guatemalteco (sintéticos), NIT 71452362, Guatemala, GTQ (del nombre de la carpeta y del NITEmisor de la FEL)
- ¿Qué marco contable adoptó la entidad? → NIIF para las PYMES, según el perfil de Guatemala (F-33); sin respuesta, se tomó la sugerida
- ¿Cuál es el periodo que se está cerrando? → 2026-09, el último con 10-contabilidad/
- ¿Qué cuentas cruzan las facturas? → Ventas 4135; compras 5135, 5145, 5195; IVA generado 2408; IVA descontable 2408 (las que sostienen las facturas del periodo)
- ¿Qué cuentas se concilian contra auxiliar y qué cuentas bancarias se esperan? → 1305 y 2205; bancos andino-15101 y pacifico-15102
- ¿Qué checklist se usa? → El de la organización, 00-referencia/checklist-cierre.csv
- ¿Quién aprueba el cierre y qué festivos hay? → Sofía León (C-09 del checklist); festivos: no se dieron
- ¿Dónde se guarda el estado? → estado-finanzas/71452362-consultores-del-pacifico-guatemalteco-sinteticos
- ¿Acepta los términos? → Sí, José Francisco Ñáñez, 2026-10-06
- ¿Se marca la carpeta con _CRITERIO_FINANZAS.txt? → Sin respuesta explícita: no se marcó

## Fuentes

- `2026-09/20-bancos/andino-15101/extracto.csv`

La salida quedó en `estado-finanzas/71452362-consultores-del-pacifico-guatemalteco-sinteticos/corridas/salida-bank-reconcile.md`. La corrida quedó registrada como `2026-10-06-bank-reconcile-1`.