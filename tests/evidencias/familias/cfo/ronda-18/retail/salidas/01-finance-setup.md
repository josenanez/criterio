# /criterio-finance:finance-setup finanzas/900765432-almacenes-caribe

Terminé. Dejo el resultado.

## Listo — Almacenes Caribe

**Lo que miré:** 74 archivos · periodos 2026-01 a 2026-09 · 0 fuera de la estructura.
**Términos:** José Francisco Ñáñez los aceptó para la versión 1.9.0, que usa los términos 1.6, el 2026-10-06. El comprobante está en `.criterio/terminos/aceptacion-criterio-finance-1.9.0-2026-10-06.md` y `.pdf`.

**Estado del cierre de 2026-09:** Sofía León escribió el 2026-10-05, en `2026-09/40-soportes/correo-estado-del-cierre.md`, que el cierre está cerrado. El avance con evidencia es del 53,85 %, y el declarado, también del 53,85 %.

- **Señal de lo declarado contra lo evidenciado:** el motor encontró 11 señales abiertas en total. Una dice que el cierre se reporta cerrado y hay 10 señales abiertas que ese estado no explica (`declared_close_vs_evidence`).
- **Cumplidas con evidencia:** C-01 a C-05.
- **En plazo:** C-06 y C-07.
- **Bloqueadas:** C-08 y C-09.
- **Ruta crítica:** C-07 → C-08 → C-09.
- **Las otras 10 señales, por tipo:**

| Señal | Cuántas |
|---|---|
| `ledger_vs_trial_balance` | 2 |
| `einvoice_duplicate` | 2 |
| `bank_unreconciled` | 1 |
| `einvoice_amount_mismatch` | 1 |
| `sale_unsettled` | 1 |
| `fee_over_rate` | 1 |
| `settlement_short` | 1 |
| `reconciliation_stale` | 1 |

**Pendientes:**
- **Grupo NIIF:** ningún documento lo declara. Dejé «grupo 1» por omisión y falta que alguien lo confirme.
- **Checklist:** no está aprobado y una persona tiene que aprobarlo antes de darlo por bueno.
- **Documento no procesado:** `compute` dice que hay 1 documento no procesado, pero el reporte afirma que todo se procesó. No pude explicar la diferencia; hay que revisarla.
- **Marca `_CRITERIO_FINANZAS.txt`:** no la dejé, porque nadie la autorizó.
- **Reloj:** sin tarea programada, porque nadie la confirmó. A mano se corre con `/criterio-finance:finance-wake`.

**Qué falta para mejorar el resultado:** hay auxiliar de 2205 (proveedores) en agosto y no en septiembre. Su falta es la señal.

Dejé estos archivos:
- La configuración, en `.criterio/finanzas/900765432-almacenes-caribe/config.json`.
- El reporte, en `estado-finanzas/900765432-almacenes-caribe/cierre/2026-09/reporte-close-status.md`.
- La salida de esta corrida, en `estado-finanzas/900765432-almacenes-caribe/corridas/salida-finance-setup.md`.
- La corrida registrada como `2026-10-06-finance-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.