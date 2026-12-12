# /criterio-finance:finance-setup finanzas/900123456-banco-andino

## Listo: Banco Andino

Clara quedó configurada para Banco Andino y mostró el primer estado del cierre de 2026-09. Como no había nadie para responder, tomé la respuesta sugerida en cada pregunta y la dije en una línea.

- **Documentos:** procesé 76 archivos de los periodos 2026-01 a 2026-09 y del presupuesto 2026. Ninguno está fuera de la estructura.
- **Configuración:** `.criterio/finanzas/900123456/config.json`. El periodo es 2026-09 y la moneda COP. El marco contable es "grupo 1", el valor por defecto del ejemplo, que no verifiqué contra `FUENTES.es.md`.
  - **Cuentas de facturas:** ventas 4135, compras 5135, 5145 y 5195, IVA 2408. Salen de las facturas del periodo.
  - **Cuentas contra auxiliar:** 1305 y 2205. La cuenta transitoria es la 2905.
  - **Bancos:** andino-1101 y pacifico-1102.
- **Términos:** José Francisco Ñáñez los aceptó para la versión 2.2.0 (términos 1.6), con fecha 2026-10-06. El comprobante está en `.criterio/terminos/aceptacion-criterio-finance-2.2.0-2026-10-06.md` y `.pdf`.
- **Marca:** dejé `_CRITERIO_FINANZAS.txt` en la carpeta de documentos, como sugería la respuesta por defecto.
- **Estado del cierre:**
  - Sofía León lo declaró "en curso" en su correo del 2026-10-05.
  - El avance con evidencia es 42,31 %, frente a 53,85 % declarado.
  - La tarea C-02 (conciliar cada cuenta bancaria) figura cumplida y no tiene soporte en `2026-09/40-soportes/`.
  - La ruta crítica es C-02 → C-07 → C-08 → C-09.
  - Dejé el checklist como no aprobado, porque eso lo decide una persona.

Para mejorarlo faltan el soporte de C-02 y la aprobación del checklist.

No creé la tarea programada diaria, porque no hubo un sí explícito. Se puede correr a mano con `/criterio-finance:finance-wake`.

El reporte completo está en `estado-finanzas/900123456-banco-andino/cierre/2026-09/reporte-close-status.md`. Lo mostrado quedó guardado en `corridas/salida-finance-setup.md` y la corrida quedó registrada.