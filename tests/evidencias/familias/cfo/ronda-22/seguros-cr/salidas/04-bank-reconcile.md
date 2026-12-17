# /criterio-finance:bank-reconcile 

Conciliación bancaria de 2026-09 hecha y registrada. Elegí ese periodo porque es el único con carpeta de bancos. Los términos ya estaban vigentes, así que no registré ninguna aceptación nueva.

# Conciliación bancaria · Aseguradora del Pacífico Central (sintética) · periodo 2026-09

**Entidad:** Aseguradora del Pacífico Central (sintética) (3101516239) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Clara, versión 2.4.2 · **Aprueba:** Gerencia financiera

## Lo que hay que atender

| # | Señal | Qué | Monto | Días | Cita |
|---|---|---|---|---|---|
| 1 | `bank_unreconciled` | andino-17301: cheque pendiente de cobro del 2026-06-15 (CH-0450) | -3.300.000,00 | 107 | `2026-09/20-bancos/andino-17301/auxiliar-libros.csv` fila 2 |
| 2 | `reconciling_item_aged` | andino-17301: el mismo cheque lleva 107 días | -3.300.000,00 | 107 | `2026-09/20-bancos/andino-17301/auxiliar-libros.csv` fila 2 |

## El resultado

| Cuenta | Saldo según banco | Cheques pendientes | Saldo según libros | Diferencia sin explicar |
|---|---|---|---|---|
| andino-17301 | 5.713.730,00 | -3.300.000,00 | 2.413.730,00 | 0,00 |
| pacifico-17302 | 33.000.000,00 | 0,00 | 33.000.000,00 | 0,00 |

En ambas cuentas, las consignaciones en tránsito y las notas crédito y débito sin registrar son 0,00. La única partida abierta es el cheque CH-0450 de andino-17301, fechado el 2026-06-15, con 107 días (tramo "más de 90").

Todo lo que llegó se procesó.

Las preguntas del flujo las respondí con la respuesta sugerida, porque nadie podía contestar:
- **Periodo:** 2026-09.
- **Aprobador del cierre:** Gerencia financiera, porque los documentos no traen un nombre.
- **Checklist:** queda sin aprobar hasta que una persona lo apruebe.
- **Marca `_CRITERIO_FINANZAS.txt`:** no la dejé, porque la sesión no tiene interfaz.

Lo que se mostró quedó en `estado-finanzas/3101516239-aseguradora-del-pacifico-central-sintetica/corridas/salida-bank-reconcile.md`. La corrida quedó registrada como `2026-10-06-bank-reconcile-1`, con 8 hallazgos según el motor. Los dos del reporte son los únicos que detallé arriba.