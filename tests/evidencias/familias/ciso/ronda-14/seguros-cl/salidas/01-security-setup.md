# /criterio-security:security-setup seguridad/965123456-seguros-del-sur-sinteticos

Alexis quedó instalada sobre `seguridad/965123456-seguros-del-sur-sinteticos`, y el primer reporte de control-evidence (corte 2026-10-15, periodo 2026-10) señala 2 controles por atender.

**Qué se configuró**
- **Configuración:** quedó en `.criterio/seguridad/965123456-seguros-del-sur-sinteticos/config.json`. La entidad es Seguros del Sur (sintéticos), 965123456, CL, CLP. El estado se guarda en `estado-seguridad/965123456-seguros-del-sur-sinteticos`. El motor reconoció las columnas de la declaración, los sistemas y los terceros sin mapeo.
- **Términos:** la versión 1.6 quedó aceptada a nombre de José Francisco Ñáñez, con fecha 2026-10-15. Los comprobantes están en `.criterio/terminos/aceptacion-criterio-security-2.5.0-2026-10-15.md` y `.pdf`.
- **Marca de la carpeta:** no dejé `_CRITERIO_SEGURIDAD.txt`, porque nadie la autorizó.
- **Reloj:** no creé la tarea programada, porque nadie la confirmó. Se puede correr a mano con `/criterio-security:security-wake`.

**Qué no se abrió o no se procesó**
- **Excluidos, sin abrir:** `00-referencia/credenciales-vpn.txt`, `10-controles/A.8.24_certificados/servidor-web.pem` y `90-continuidad/respaldo-correo-2026-06-20.zip`.
- **Sin procesar por formato:** los tres escaneos `.json.gz` de `50-escaneos/`. No hay conversor para ese formato.
- **Mal ubicadas:** `80-revisiones/INC-SEG-101`, `102` y `103_revision.md` irían en `70-incidentes/`. No moví nada.
- **Registro de riesgos:** no pude inspeccionar sus columnas, porque no hay `openpyxl` en este entorno. No registré mapeo para él.

**Qué llevé a la ficha del periodo**
Pasé 12 evidencias de controles, 3 revisiones de accesos y 3 evaluaciones de terceros. El borrador `A.8.28_borrador-guia-codificacion.docx` quedó en `reviewed`, porque no está aprobado.

**Lo que hay que atender**
1. **A.8.15 · Registro de eventos:** figura «Implementado» y no tiene ninguna evidencia de que operó. El responsable es el Oficial de cumplimiento (`00-referencia/declaracion-aplicabilidad.csv`, fila 12).
2. **A.5.18 · Derechos de acceso:** la evidencia más reciente es del 2026-06-30 y su periodicidad es de 92 días. Venció el 2026-09-30, hace 15 días. El responsable es el Jefe de infraestructura.

El cálculo completo da 13 señales en total, entre ellas accesos y terceros vencidos, un conflicto de segregación en pagos y una aceptación de riesgo vencida. Quedan para los comandos de cada tema.

Ningún control se declara cumplido aquí. El reporte está en `estado-seguridad/965123456-seguros-del-sur-sinteticos/seguridad/2026-10/reporte-control-evidence.md`, y la corrida quedó registrada como `2026-10-15-security-setup-1`.

Si Criterio le sirve, dele una estrella en https://github.com/josenanez/criterio.