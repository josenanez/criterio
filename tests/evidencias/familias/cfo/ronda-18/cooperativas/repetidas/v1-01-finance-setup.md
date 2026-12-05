# /criterio-finance:finance-setup finanzas/1790012345001-cooperativa-sierra-alta

## Listo: Cooperativa Sierra Alta

**Lo que miré:** 68 archivos, con periodos de 2026-01 a 2026-09 y el presupuesto 2026. Ninguno está fuera de la estructura.

**Términos:** José Francisco Ñáñez los aceptó para la versión 1.9.0 (términos 1.6). El comprobante está en `.criterio/terminos/aceptacion-criterio-finance-1.9.0-2026-10-06.md` y en `.pdf`.

Quedan dos datos por confirmar:
- **Marco contable:** registré NIIF (F-06 y F-08). Una cooperativa la supervisa la SEPS, y esa norma no está en las fuentes.
- **Festivos:** no hay en los documentos, así que la lista quedó vacía.

El cálculo levantó 8 señales. El reporte de close-status muestra solo la del checklist. Las otras 7 son:
- una factura sin registro y un registro sin factura;
- una cuenta sin conciliar;
- una interfaz con diferencia;
- dos requerimientos del auditor sin respuesta;
- una conciliación vencida.

Esas 7 las muestran los otros comandos.

### Estado del cierre de 2026-09

El reporte quedó en `estado-finanzas/1790012345001-cooperativa-sierra-alta/cierre/2026-09/reporte-close-status.md`. El correo de Sofía León del 2026-10-05 declara el cierre «en curso».

- **Avance con evidencia:** 46.15 %, igual al declarado.
- **Tarea vencida:** C-05, Registrar provisiones y causaciones (Jorge Vela). Venció el 2026-10-05 y no tiene evidencia.
- **Ruta crítica:** C-05 → C-07 → C-08 → C-09. Las tres últimas están bloqueadas por C-05.
- **Checklist:** no está aprobado.
- **Lo que no se pudo procesar:** nada, todo lo que llegó se procesó.

| Id | Tarea | Responsable | Vence | Estado |
|---|---|---|---|---|
| C-01 | Cerrar los módulos de ventas, compras e inventarios | Lucía Mora | 2026-10-01 | cumplida con evidencia |
| C-02 | Conciliar cada cuenta bancaria | Andrés Paz | 2026-10-02 | cumplida con evidencia |
| C-03 | Cruzar las facturas emitidas con las ventas | Lucía Mora | 2026-10-02 | cumplida con evidencia |
| C-04 | Conciliar cartera contra su auxiliar | Marta Ríos | 2026-10-05 | cumplida con evidencia |
| C-05 | Registrar provisiones y causaciones | Jorge Vela | 2026-10-05 | vencida |
| C-06 | Preparar los papeles de trabajo de impuestos | Elena Cruz | 2026-10-07 | en plazo |
| C-07 | Cuadrar el balance de comprobación | Lucía Mora | 2026-10-07 | bloqueada por C-05 |
| C-08 | Revisar el cierre y sus soportes | Sofía León | 2026-10-08 | bloqueada por C-07 |
| C-09 | Aprobar el cierre del periodo | Sofía León | 2026-10-09 | bloqueada por C-08 |

**Para que sea mejor:**
- el extracto de pacifico-2302, porque solo hay su auxiliar;
- el auxiliar de la cuenta 2905 de agosto;
- la aprobación del checklist por una persona.

**Cuándo vuelvo:** sin reloj. No hubo un sí a la tarea programada, así que se corre a mano con `/criterio-finance:finance-wake`.

También quedó sin marca: no dejé `_CRITERIO_FINANZAS.txt` en la carpeta, porque la sesión no tenía a nadie que lo autorizara. Dejé registrada la corrida `2026-10-06-finance-setup-1`.