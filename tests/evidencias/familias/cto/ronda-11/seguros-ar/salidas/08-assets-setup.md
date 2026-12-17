# /criterio-assets:assets-setup tecnologia/30715192843-aseguradora-del-rio-de-la-plata-sintetica

Domingo quedó configurado sobre Aseguradora del Río de la Plata Sintética (30715192843). El primer `asset-check` del periodo 2026-10 encontró 6 señales.

**Lo que configuré**
- Carpeta: `tecnologia/30715192843-aseguradora-del-rio-de-la-plata-sintetica`, la única candidata. Tiene 25 documentos.
- Configuración: `.criterio/activos/30715192843/config.json`.
- Política tomada del PDF: 15 % de licencias sin uso, 5 % de tolerancia sobre el presupuesto de la nube y plan de salida probado cada 12 meses.
- Publicación en Rostrum: sí. El estado queda en `estado-tecnologia/30715192843-aseguradora-del-rio-de-la-plata-sintetica`.
- Marca `_CRITERIO_TECNOLOGIA.txt`: no la dejé, porque no hubo un sí.
- Reloj: sin reloj, también porque no hubo un sí. Se corre a mano con `/criterio-assets:assets-wake`.
- Términos 1.6: aceptados a nombre de José Francisco Ñáñez el 2026-11-25. El comprobante está en `.criterio/terminos/aceptacion-criterio-assets-1.1.3-2026-11-25.md` y `.pdf`.

**La ficha 2026-10**
- Excepciones: A-320, hasta 2026-09-30, y A-101, hasta 2027-03-31. A-103 solo se menciona en un acta ("se evaluará su reemplazo") y no tiene excepción.
- Niveles de servicio: 5 contratos, uno por proveedor, con su crédito.

**Lo que hay que atender (6 señales)**

| Activo | Señal | Días |
|---|---|---|
| A-310 · Servidor de la base de datos de clientes | Sin soporte desde 2025-12-31 y sin excepción | 329 |
| A-330 · Gestor de colas de mensajes | Sin soporte desde 2026-04-30 y sin excepción | 209 |
| A-320 · Sistema operativo del servidor de pagos | Sin soporte desde 2026-06-30; su excepción venció el 2026-09-30 | 148 |
| A-210 · Servidor de integración | Sin dueño | — |
| A-220 · Balanceador de carga | Sin dueño | — |
| A-230 · Repositorio de archivos | Sin dueño | — |

Si un activo se renueva, se retira o se exceptúa lo decide el comité de arquitectura.

No hice preguntas a nadie. Todo salió de los documentos y de las respuestas sugeridas. La corrida quedó registrada como `2026-11-25-assets-setup-1`.

Archivos en `estado-tecnologia/30715192843-aseguradora-del-rio-de-la-plata-sintetica`:
- `activos/2026-10/reporte-asset-check.md`
- `corridas/salida-assets-setup.md`

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.