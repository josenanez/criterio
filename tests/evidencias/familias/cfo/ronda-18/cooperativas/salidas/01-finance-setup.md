# /criterio-finance:finance-setup finanzas/1790012345001-cooperativa-sierra-alta

## Listo — Cooperativa Sierra Alta

**Lo que miré:** 68 archivos, periodos 2026-01 a 2026-09, un presupuesto (2026) y 0 archivos fuera de la estructura.
**Términos:** José Francisco Ñáñez aceptó la versión 1.9.0 (términos 1.6). El comprobante está en `.criterio/terminos/aceptacion-criterio-finance-1.9.0-2026-10-06.md` y `.pdf`.

Como nadie podía contestar, tomé cada respuesta de los documentos. Quedan registradas en la ficha del cierre:
- **Entidad:** Ecuador, USD.
- **Marco contable:** NIIF según la Superintendencia de Compañías (F-06 y F-08). Las fuentes registradas no incluyen el régimen de la SEPS para cooperativas, así que no lo asumí.
- **Cuentas que cruzan las facturas:** las que sostienen facturas del periodo.
  - Ventas: 4135.
  - Compras: 5135, 5145 y 5195.
  - IVA generado y descontable: 2408.
- **Cuentas que se concilian contra auxiliar:** 1305 y 2205, que tienen auxiliar en agosto y septiembre.
- **Cuenta puente:** 2905. Su auxiliar existe solo en septiembre, por eso no entra en la lista de conciliación.
- **Bancos esperados:** andino-2301 y pacifico-2302.
- **Quién aprueba:** Sofía León.
- **Festivos:** ninguno informado.
- **Checklist:** el de `00-referencia/checklist-cierre.csv`, sin aprobar.

**La marca `_CRITERIO_FINANZAS.txt`:** no la dejé. La prueba no la autorizó.

# Estado del cierre · Cooperativa Sierra Alta · periodo 2026-09

**Estado declarado:** en curso (correo de Sofía León, 2026-10-05). **Avance con evidencia:** 46.15 %. **Avance declarado:** 46.15 %, ponderados por criticidad.

**Lo que hay que atender:** C-05 «Registrar provisiones y causaciones» (Jorge Vela) venció el 2026-10-05 y no tiene evidencia. Está en la ruta crítica C-05 → C-07 → C-08 → C-09, así que bloquea el cuadre, la revisión y la aprobación del cierre.

Las cuatro tareas cumplidas (C-01 a C-04) tienen su soporte en `2026-09/40-soportes/`.

El cálculo trae 9 señales en total: facturas sin registro y registros sin factura, una cuenta sin conciliar, una diferencia de interfaz, 2 requerimientos de auditoría sin respuesta, una cuenta puente sin responsable, una conciliación vencida y la tarea C-05 vencida. El reporte de `close-status` muestra solo la última. El detalle de las demás sale con los comandos de cada tema.

El reporte completo quedó en `estado-finanzas/1790012345001-cooperativa-sierra-alta/cierre/2026-09/reporte-close-status.md`.

**Qué falta para que esto sea mejor:**
- Un responsable para la cuenta puente 2905.
- El checklist aprobado por una persona.
- El extracto de pacifico-2302, que hoy solo tiene el auxiliar de libros.
- Los festivos del calendario.

**Cuándo vuelvo:** sin reloj, porque nadie confirmó la tarea programada. Se corre a mano con `/criterio-finance:finance-wake`.

La corrida quedó registrada como `2026-10-06-finance-setup-1`, con 9 hallazgos.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.