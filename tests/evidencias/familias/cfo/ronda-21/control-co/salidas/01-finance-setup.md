# /criterio-finance:finance-setup finanzas/900000001-distribuidora-control

Clara quedó configurada para Distribuidora Control (NIT 900000001) y ya calculó el estado del cierre de 2026-09.

**Lo que miré:** 76 archivos, periodos 2026-01 a 2026-09 y el presupuesto 2026. No hay nada fuera de la estructura.

**Estado del cierre:**
- **Declarado:** "en curso", según el correo de Sofía León del 2026-10-05.
- **Avance con evidencia:** 53,85 %, igual al declarado.
- **Cumplidas con evidencia:** C-01 a C-05.
- **En plazo:** C-06 y C-07.
- **Bloqueadas:** C-08 depende de C-07 y C-09 depende de C-08.
- **Ruta crítica:** C-07 → C-08 → C-09.

El motor no encontró señales abiertas. El checklist es el de la organización, pero queda sin aprobar hasta que una persona lo apruebe.

**Términos:** José Francisco Ñáñez los aceptó para la versión 2.2.0 (términos 1.6). El comprobante quedó en `.criterio/terminos/aceptacion-criterio-finance-2.2.0-2026-10-06.md` y `.pdf`.

Como nadie podía responder, tomé las respuestas de los documentos:
- **Cuentas de facturas:** ventas 4135, compras 5135, 5145 y 5195, IVA 2408. Son las que respaldan las facturas.
- **Conciliación y transitoria:** concilio 1305 y 2205; 2905 queda como transitoria.
- **Bancos:** andino-5301 y pacifico-5302.
- **Aprobador:** Contralor, que es el valor por defecto. Nadie lo confirmó.
- **Marca:** dejé `_CRITERIO_FINANZAS.txt` en la carpeta de la entidad.
- **Sector del checklist:** puse "distribucion" por el nombre de la entidad. Nadie lo confirmó.

Quedaron fuera de la configuración la tarea programada (no hay reloj; se corre a mano con `/criterio-finance:finance-wake`) y los feriados, salvo el 2026-10-12 que viene del ejemplo.

Para mejorar el resultado faltan los soportes de C-06 y C-07 y que alguien apruebe el checklist.

**Archivos:**
- Configuración: `.criterio/finanzas/900000001/config.json`
- Reporte: `estado-finanzas/900000001-distribuidora-control/cierre/2026-09/reporte-close-status.md`
- Salida de la corrida: `estado-finanzas/900000001-distribuidora-control/corridas/salida-finance-setup.md`

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio.