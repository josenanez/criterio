# /criterio-assets:assets-setup tecnologia/155612345-2-2019-banco-del-istmo-sintetico

Domingo quedó instalado sobre Banco del Istmo Sintético (155612345-2-2019, PA, USD), periodo 2026-10. Como no había nadie que respondiera, tomé las respuestas de los documentos.

- **Configuración:** quedó en `.criterio/activos/155612345-2-2019/config.json`. Los umbrales salen de la política: 15 % de licencias sin uso y 5 % sobre el presupuesto de la nube. Rostrum quedó en sí.
- **Términos 1.6:** José Francisco Ñáñez los aceptó el 2026-11-25. El comprobante está en `.criterio/terminos/aceptacion-criterio-assets-0.9.0-2026-11-25.md`, con su PDF.
- **Marca `_CRITERIO_TECNOLOGIA.txt`:** no la dejé, porque nadie la autorizó.
- **Ficha 2026-10:** registré 2 excepciones y 4 niveles de servicio.
  - **Excepciones:** A-320 hasta 2026-09-30 y A-101 hasta 2027-03-31.
  - **Niveles de servicio:** Centro de Datos Uno, Enlaces del Pacífico, Mesa de Ayuda Sintética y Nube Andina.
  - **A-103:** el acta solo la menciona, así que no tiene excepción.
- **Señales:** el motor encontró 13. El reporte de activos (`asset-check`) muestra 4:
  - **A-310:** servidor de la base de datos de clientes, sin soporte desde 2025-12-31 y sin excepción.
  - **A-320:** sistema operativo del servidor de pagos, con la excepción vencida el 2026-09-30.
  - **A-210 y A-220:** sin dueño en el inventario.
- **Las otras 9 señales:** no las vi en detalle, porque el setup solo muestra el reporte de activos. Son faltantes y sobrantes de licencias, incumplimientos de proveedores sin crédito en la factura, cuentas de la nube sobre su presupuesto y un proveedor sin plan de salida.
- **Reloj:** no lo programé, porque nadie lo confirmó. Para correr a Domingo a mano: `/criterio-assets:assets-wake`.

La salida quedó en `estado-tecnologia/155612345-2-2019-banco-del-istmo-sintetico/corridas/salida-assets-setup.md` y la corrida se registró como `2026-11-25-assets-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.