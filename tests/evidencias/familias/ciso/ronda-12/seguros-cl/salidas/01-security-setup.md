# /criterio-security:security-setup seguridad/965123456-seguros-del-sur-sinteticos

Alexis quedó instalada sobre Seguros del Sur (sintéticos), 965123456. La ficha de 2026-10 está hecha y la corrida quedó registrada. No hice preguntas: usé las respuestas sugeridas por los documentos.

- **Configuración:** `.criterio/seguridad/965123456-seguros-del-sur-sinteticos/config.json`. La validó el motor sin problemas.
- **Términos:** la versión 1.6 quedó aceptada por José Francisco Ñáñez el 2026-10-15. El comprobante está en `.criterio/terminos/aceptacion-criterio-security-2.3.0-2026-10-15.md` y `.pdf`.
- **Marca de la carpeta:** dejé `_CRITERIO_SEGURIDAD.txt` en la carpeta. En la prueba tomé el sí por omisión.
- **No abrí tres archivos** por ser credenciales, una llave o un respaldo:
  - `00-referencia/credenciales-vpn.txt`
  - `10-controles/A.8.24_certificados/servidor-web.pem`
  - `90-continuidad/respaldo-correo-2026-06-20.zip`
- **Fuera de lugar:** `80-revisiones/INC-SEG-101`, `102` y `103_revision.md` irían en `70-incidentes/`. No moví nada.
- **Ficha (`seguridad/2026-10/ficha.json`):** llevé 12 evidencias de controles, 3 revisiones de accesos y 3 evaluaciones de terceros. El borrador A.8.28 va como revisado, no como evidencia.
- **Señales:** salieron 10. El reporte de control-evidence muestra 2: el control A.8.15 figura «Implementado» y no tiene evidencia, y la evidencia de A.5.18 venció el 2026-09-30 (15 días). Las otras 8, con sus citas, están en `resultados.json`:
  - 2 revisiones de accesos vencidas
  - 2 evaluaciones de terceros vencidas
  - 1 aceptación de riesgo vencida
  - 1 excepción sin aprobación
  - 1 excepción sin responsable
  - 1 control sin responsable
- **Registro de riesgos:** `40-riesgos/registro-riesgos.xlsx` no se abre con openpyxl (error de estilos), pero el motor sí lo procesó y detectó la aceptación vencida.
- **Reloj:** sin reloj, porque nadie confirmó una tarea programada. Se corre a mano con `/criterio-security:security-wake`.

Todo lo que mostré, incluido el reporte, está en `estado-seguridad/965123456-seguros-del-sur-sinteticos/corridas/salida-security-setup.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.