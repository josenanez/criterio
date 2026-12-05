# /criterio-roles:roles-setup talento/900888321-clinica-altos-del-valle-sintetica

Norma quedó instalada sobre la Clínica Altos del Valle Sintética (900888321) y el primer reporte de perfiles está generado. Nadie contestó preguntas en esta sesión de prueba, así que tomé cada respuesta de los documentos.

**Qué quedó hecho**
- **Configuración:** `.criterio/perfiles/900888321/config.json`.
- **Términos:** la versión 1.6 quedó aceptada a nombre de José Francisco Ñáñez, con fecha 2026-11-16. Los comprobantes están en `.criterio/terminos/aceptacion-criterio-roles-1.8.0-2026-11-16.md` y `.pdf`.
- **Marca de la carpeta:** dejé `_CRITERIO_TALENTO.txt` en la carpeta de la entidad.
- **Reloj:** no creé ninguna tarea programada. Se corre a mano con `/criterio-roles:roles-wake`.
- **Corrida:** quedó registrada con 15 hallazgos en total, entre todas las revisiones. Lo que te muestro abajo son solo las 9 señales del reporte de perfiles.

**Respuestas que tomé de los documentos**
- **Estándar:** CUOC, con la descarga sintética de `00-referencia/estandar/`. Comprobé que se procesa trayendo la ocupación 22211 («Profesionales de enfermería sintéticos»).
- **Estudios:** Bachiller equivale a CINE 3 y Profesional a CINE 6. Salen de los niveles que usan los 7 perfiles.
- **Revisión de perfiles:** cada 12 meses, según la política de selección.
- **Diferencia entre pares del mismo perfil:** 30 %, según la política de compensación.
- **Prohibido pedir:** edad, sexo, estado civil y fotografía. Las políticas no lo cambian.
- **Estado:** `estado-talento/900888321-clinica-altos-del-valle-sintetica`.
- **Ficha del periodo:** 2026-11 (`profile-record`). Extraje los 7 perfiles a mano.

**Primer reporte (profile-check): 9 señales en 7 perfiles**
- **Estudios que no corresponden:** PS-03 (Auxiliar de enfermería) pide Profesional y su ocupación exige menos; PS-07 (Director médico) pide Bachiller y su ocupación exige más.
- **Sin ocupación en el estándar:** PS-05 (Camillero) trae el código 32999, que no está en la CUOC; PS-06 (Coordinador de citas) no trae código.
- **Revisión vencida:** PS-01 (Enfermero jefe de hospitalización) tocaba revisarlo el 2026-02-01, hace 288 días.
- **Del estándar sin recoger:** PS-01 no recoge «Normativa de habilitación de servicios de salud»; PS-04 (Médico general de consulta externa) no recoge «Análisis de necesidades».
- **Requisitos sin tarea:** PS-02 (Enfermero de urgencias) R5 «Mujer menor de 30 años»; PS-07 R4 «Dominio del inglés técnico».

El reporte completo, con citas y fuentes, está en `estado-talento/900888321-clinica-altos-del-valle-sintetica/perfiles/2026-11/reporte-profile-check.md`.

El cálculo trae además otras señales que este reporte no muestra. Hay requisitos que la política no permite pedir (4), una diferencia de pago sin justificar (1) y un solapamiento entre perfiles (1). Las muestran `profile-language`, `salary-check` y `profile-map`.

**Pendientes**
- Dos fotos `.jpg` (CAN-902 y CAN-906) no se procesan por formato no soportado.
- Al escribir la ficha puse el código 32999 de PS-05 tal como lo dice el perfil, aunque no esté en la CUOC. Si quieres, propongo uno con `ocupacion` para que lo apruebes.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.