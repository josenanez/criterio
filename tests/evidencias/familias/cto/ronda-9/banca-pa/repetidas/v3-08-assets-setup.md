# /criterio-assets:assets-setup tecnologia/155612345-2-2019-banco-del-istmo-sintetico

Domingo quedó instalado sobre Banco del Istmo Sintético (155612345-2-2019), con la configuración en `.criterio/activos/155612345-2-2019-banco-del-istmo-sintetico/config.json`. La primera ficha y el reporte `asset-check` del periodo 2026-10 están generados, y la corrida quedó registrada con 13 señales en total.

Nadie respondió preguntas en esta sesión, así que tomé en cada una la respuesta sugerida por los documentos:
- **Entidad y periodo:** país PA, moneda USD, periodo 2026-10, el de las tablas.
- **Umbrales:** 15 % de licencias sin uso y 5 % sobre el presupuesto de la nube, tal como dice la política.
- **Publicar en Rostrum:** sí.
- **Términos:** José Francisco Ñáñez aceptó la versión 1.6 con fecha 2026-11-25. El comprobante está en `.criterio/terminos/aceptacion-criterio-assets-0.9.0-2026-11-25.md` y `.pdf`.
- **Marca `_CRITERIO_TECNOLOGIA.txt`:** no la dejé, porque ningún documento la autoriza.
- **Reloj (tarea programada):** no lo creé, porque pide un sí explícito. Para correrme a mano: `/criterio-assets:assets-wake`.

La ficha (`estado-tecnologia/155612345-2-2019-banco-del-istmo-sintetico/activos/2026-10/ficha.json`) lleva lo que traen las actas y los contratos:
- **Excepciones aprobadas:** A-320 hasta 2026-09-30 y A-101 hasta 2027-03-31. A-103 solo aparece mencionado en el acta, sin excepción.
- **Niveles de servicio:** los cuatro contratos, con su crédito.

El reporte `asset-check` marca cuatro cosas que atender:
- **A-310**, servidor de la base de datos de clientes: sin soporte desde 2025-12-31 y sin excepción aprobada (329 días).
- **A-320**, sistema operativo del servidor de pagos: su excepción venció el 2026-09-30 y el fabricante ya no lo soporta (148 días).
- **A-210** y **A-220**: el inventario no les asigna dueño.

Las otras señales de licencias, proveedores y nube las muestran sus propios comandos.

Lo que mostré a la persona queda en `estado-tecnologia/155612345-2-2019-banco-del-istmo-sintetico/corridas/salida-assets-setup.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.