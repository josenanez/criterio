# /criterio-security:security-setup seguridad/900777888-cooperativa-control-sintetica

Alexis quedó lista sobre Cooperativa Control Sintética (900777888, CO), periodo 2026-10.

- **Configuración:** está en `.criterio/seguridad/900777888/config.json`. Las cabeceras de la declaración, los sistemas y los terceros eran las estándar, así que `columns` quedó vacío. No abrí `40-riesgos/registro-riesgos.xlsx`, así que sus cabeceras no se comprobaron.
- **Términos:** José Francisco Ñáñez aceptó la versión 1.6 el 2026-10-15. Los comprobantes están en `.criterio/terminos/aceptacion-criterio-security-2.5.0-2026-10-15.md` y `.pdf`.
- **Excluidos, sin abrir:** `00-referencia/credenciales-vpn.txt`, `10-controles/A.8.24_certificados/servidor-web.pem` y `90-continuidad/respaldo-correo-2026-06-20.zip`.
- **Fuera de lugar:** `80-revisiones/INC-CTL-101_revision.md` iría en `70-incidentes/`. No lo moví.
- **Procesé:**
  - 13 evidencias de controles.
  - 4 revisiones de accesos.
  - 3 evaluaciones de terceros.
  - El borrador `A.8.28_borrador-guia-codificacion.docx` no cuenta como evidencia.
- **Resultado:**
  - El control 8.28 (Codificación segura, "En implementación") no tiene evidencia de que operó.
  - El 8.16 vence el 2026-10-16.
  - Los controles 8.7, 8.8, 8.13 y 8.15 vencen el 2026-10-31.
  - `compute` no marcó ninguna señal ni problema. Marcó 3 archivos como no procesados, que son los excluidos.
- **Marca y reloj:** no dejé la marca `_CRITERIO_SEGURIDAD.txt` ni creé el reloj, porque nadie los autorizó en esta sesión. El reloj se puede lanzar a mano con `/criterio-security:security-wake`.
- **Corrida registrada:** `2026-10-15-security-setup-1`.

El reporte completo está en `estado-seguridad/900777888-cooperativa-control-sintetica/seguridad/2026-10/reporte-control-evidence.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.