# /criterio-finance:finance-setup finanzas/900123456-banco-andino

## Listo: Banco Andino

**Lo que miré:** 75 archivos. Hay 9 periodos (2026-01 a 2026-09) y el presupuesto 2026. Ningún archivo está fuera de la estructura.

**Términos:** José Francisco Ñáñez los aceptó para la versión 1.9.0 (términos 1.6). El comprobante quedó en `.criterio/terminos/aceptacion-criterio-finance-1.9.0-2026-10-06.md` y `.pdf`.

**Respuestas que tomé de los documentos, sin que nadie las confirmara:**
- **Entidad:** Banco Andino, NIT 900123456, Colombia, COP.
- **Marco contable:** grupo 1 del Decreto 2420 de 2015 (F-05). Solo se registra.
- **Periodo que se cierra:** 2026-09.
- **Cuentas de las facturas:** ventas 4135; compras 5135, 5145 y 5195; IVA generado y descontable 2408. Son las que sostienen facturas de septiembre.
- **Cuentas contra auxiliar:** 1305 y 2205, y 2905 como cuenta puente.
- **Bancos esperados:** andino-1101 y pacifico-1102.
- **Checklist:** el de la organización, `00-referencia/checklist-cierre.xlsx`.
- **Quién aprueba el cierre:** Sofía León, que tiene asignada la tarea C-09.

**No quedó nada de lo siguiente:**
- **Marca `_CRITERIO_FINANZAS.txt`:** no la dejé, porque nadie dio el sí.
- **Tarea programada:** no la creé, por la misma razón.
- **Revisión a mano:** corre con `/criterio-finance:finance-wake`.
- **Aprobación del checklist:** lo dejé como aprobado por la organización sin confirmarlo, porque no hay un documento que lo diga.

### Estado del cierre 2026-09

Sofía León declaró el cierre «en curso» el 2026-10-05. El avance con evidencia es 42,31 % y el declarado es 53,85 %.

Hay una señal que atender. La tarea C-02, conciliar cada cuenta bancaria (Andrés Paz), figura cumplida y no hay soporte en `2026-09/40-soportes/`. Eso deja bloqueadas C-07, C-08 y C-09. La ruta crítica es C-02 → C-07 → C-08 → C-09.

El motor calculó 11 señales en total sobre el periodo. El reporte `close-status` solo muestra la de C-02. Las otras 10 quedaron en `resultados.json`:
- 2 de interfaces (un lote sin contabilizar y otro contabilizado dos veces)
- 2 del mayor contra el balance de comprobación
- 1 de balance de comprobación descuadrado
- 2 de bancos sin conciliar
- 1 de partida vieja en la cuenta puente
- 1 de factura con diferencia de monto
- 1 de partida conciliatoria vieja

El reporte completo está en `estado-finanzas/900123456-banco-andino/cierre/2026-09/reporte-close-status.md`.

**Qué falta para mejorar el resultado:** el soporte de C-02 y cualquier otro documento que declare el estado del cierre además del correo del 2026-10-05.

**Cuándo vuelvo:** sin reloj.

La salida quedó en `estado-finanzas/900123456-banco-andino/corridas/salida-finance-setup.md` y la corrida se registró como `2026-10-06-finance-setup-1`. No medí los minutos hasta el primer resultado.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.