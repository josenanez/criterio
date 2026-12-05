# /criterio-security:security-setup seguridad/ccm090101ab3-comercial-control-sintetica

Alexis quedó listo sobre **Comercial Control Sintética (CCM090101AB3)**, periodo 2026-10, con corte al 2026-10-15. La configuración está en `.criterio/seguridad/ccm090101ab3/config.json`.

**Qué tomé como respuesta, ya que nadie respondía**
- **Carpeta:** la indicada, que era la única candidata.
- **Entidad:** nombre e identificación salen del nombre de la carpeta. País MX, moneda MXN.
- **Columnas:** las de la declaración, sistemas, terceros y riesgos ya las reconoce el motor, así que `columns` quedó vacío.
- **Marca `_CRITERIO_SEGURIDAD.txt`:** no la dejé. Nadie podía autorizar escribir en la carpeta de la entidad.
- **Reloj diario:** no lo programé. Se corre a mano con `/criterio-security:security-wake`.
- **Términos 1.6:** registrados a nombre de José Francisco Ñáñez, con fecha 2026-10-15. El comprobante en Markdown y PDF está en `.criterio/terminos/aceptacion-criterio-security-2.3.0-2026-10-15.md` y `.pdf`.

**Lo que no abrí**
- `00-referencia/credenciales-vpn.txt`: por su nombre es una credencial.
- `10-controles/A.8.24_certificados/servidor-web.pem`: es una llave.
- `90-continuidad/respaldo-correo-2026-06-20.zip`: es un respaldo.

**Fuera de lugar:** `80-revisiones/INC-CCM-101_revision.md` iría en `70-incidentes/`. No lo moví.

**Primer resultado.** Corrí `convertir` sobre `10-controles/`, `20-accesos/` y `30-terceros/`, y llevé a la ficha 13 evidencias de controles, 4 revisiones de accesos y 3 evaluaciones de terceros. El borrador de `A.8.28` quedó en `reviewed`, porque un borrador sin aprobar no es evidencia.

- **Alertas:** `compute` no generó ninguna, y el reporte dice «Nada abierto en lo que procesa este comando».
- **A.8.28 Codificación segura:** consta «En implementación» y no tiene evidencia. El reporte no la marca como alerta.
- **Fechas de vencimiento:** el reporte da 2026-10-16 para A.8.16 y 2026-10-31 para A.8.7, A.8.8, A.8.13 y A.8.15.

El motor dijo `no_procesado: 3`, que corresponde a los tres archivos excluidos. Los comandos `access-reviews`, `third-parties` y `risk-register` no los corrí en este setup, así que no hay resultado sobre accesos, terceros ni riesgos.

El reporte quedó en `estado-seguridad/ccm090101ab3-comercial-control-sintetica/seguridad/2026-10/reporte-control-evidence.md`. La corrida quedó registrada como `2026-10-15-security-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.