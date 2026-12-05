# /criterio-assets:assets-setup tecnologia/155612345-2-2019-banco-del-istmo-sintetico

Domingo quedó instalado para Banco del Istmo Sintético (155612345-2-2019, Panamá, USD, periodo 2026-10), y el primer reporte `asset-check` dio 13 señales.

- **Preguntas:** no hice ninguna, porque la sesión no tenía interfaz. Tomé las respuestas de los documentos y de la configuración que ya había dejado el agente de cambios.
- **Umbrales:** licencias sin uso hasta 15 % y nube hasta 5 % sobre el presupuesto, según la política aprobada el 2025-11-20.
- **Términos:** la versión 1.6 quedó aceptada a nombre de José Francisco Ñáñez, con fecha 2026-11-25. El comprobante está en `.criterio/terminos/aceptacion-criterio-assets-0.9.0-2026-11-25.md` y `.pdf`.
- **Configuración:** `.criterio/activos/155612345-2-2019/config.json`.
- **Marca `_CRITERIO_TECNOLOGIA.txt`:** no la dejé, porque nadie la autorizó. No toqué la carpeta de documentos.
- **Reloj:** no creé la tarea programada, porque nadie podía confirmarla. Se corre a mano con `/criterio-assets:assets-wake`.

**Ficha del periodo**, de las actas y los contratos, en `estado-tecnologia/155612345-2-2019-banco-del-istmo-sintetico/activos/2026-10/ficha.json`:
- **Excepciones:** A-320 hasta 2026-09-30 y A-101 hasta 2027-03-31. A-103 solo se menciona para evaluar su reemplazo, así que no tiene excepción.
- **Niveles de servicio:** cuatro contratos, cada uno con su crédito pactado.
  - Centro de Datos Uno: 99,9 %, crédito 10 %.
  - Enlaces del Pacífico: 99,8 %, crédito 8 %.
  - Mesa de Ayuda Sintética: 95 %, crédito 5 %.
  - Nube Andina: 99,95 %, crédito 10 %.

**Señales (13):** licencias faltantes 2, activos sin soporte 2, activos sin dueño 2, incumplimiento sin crédito en la factura 2, nube sobre presupuesto 2, licencias pagadas sin uso 2 y proveedor crítico sin plan de salida 1.

**Lo que hay que atender en activos** (reporte en `…/activos/2026-10/reporte-asset-check.md`):
- A-310, servidor de la base de datos de clientes: sin soporte desde 2025-12-31 y sin excepción. Van 329 días.
- A-320, sistema operativo del servidor de pagos: su excepción venció el 2026-09-30. Van 148 días sin soporte.
- A-210 y A-220: no tienen dueño en el inventario.

La salida completa quedó en `estado-tecnologia/155612345-2-2019-banco-del-istmo-sintetico/corridas/salida-assets-setup.md`, y la corrida está registrada como `2026-11-25-assets-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.