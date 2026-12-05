# /criterio-talent:talent-setup talento/20608765432-ensambladora-del-callao-sintetica

Cándido quedó instalado sobre Ensambladora del Callao Sintética (20608765432, Perú). Procesé las hojas de vida de 10 candidatos, que dieron 13 señales, y dejé la corrida registrada.

**Lo que fijé en la configuración**, todo tomado de los documentos:
- **Plazo de cobertura:** 30 días, según la política de selección.
- **Conservación de datos:** 120 días, según la política de selección.
- **Canales mínimos:** 2, según el procedimiento de selección.
- **Estándar de ocupaciones:** O*NET, con importancia exigible desde 3,5, según la política.
- **Rostrum:** no se publica.
- **Respuesta al candidato:** ningún documento da los días, así que no la puse.
- **Marca de carpeta:** no creé `_CRITERIO_TALENTO.txt`, porque nadie la autorizó.
- **Reloj:** quedó sin reloj, porque nadie respondió a la oferta. Se corre a mano con `/criterio-talent:talent-wake`.
- **Términos:** la versión 1.6 quedó aceptada a nombre de José Francisco Ñáñez, con fecha 2026-11-16. Los comprobantes en Markdown y PDF están en `.criterio/terminos/`.

**Lo que salió de las hojas de vida:**
- **Vacantes vencidas:** VAC-81 pasó su plazo por 32 días y VAC-84 por 16. La responsable de ambas es Rocío Huamán.
- **Perfiles sin procesar:** Norma aún no ha procesado los perfiles PM-01 a PM-04. Por eso los candidatos de VAC-81, VAC-82 y VAC-83 no se contrastan requisito por requisito contra el perfil del motor. La ficha lleva la evidencia que cada hoja de vida dice.
- **Datos protegidos:** CAN-802 y CAN-806 traen fotografía, y CAN-806 también fecha de nacimiento. Solo registré el tipo y dónde están. Las fotos no se abrieron.
- **Soporte que no llegó:** CAN-802 no entregó el diploma, así que su título quedó sin soporte.
- **Fechas distintas entre hoja de vida y certificado laboral:** CAN-803 y CAN-810.
- **Otras señales del periodo:** conservación excedida (1), falta de autorización (2), decisión sin acta (1) y un requisito sin pregunta en la guía de entrevista (1). El motor no dice cuáles candidatos son.

**Un hallazgo sobre los perfiles:** PM-01 pide «Buena presencia», PM-03 pide «Profesar la religión católica» y PM-04 pide «Hombre entre 25 y 35 años». La política de selección prohíbe pedir edad, sexo y apariencia, y la religión también es un dato que no se pide. Lo dejo dicho, pero no es una decisión mía.

No se pudo procesar el registro de vacantes con openpyxl. El motor sí lo leyó, y el reporte `vacancy-status` salió bien.

Archivos en `<espacio>/`:
- `.criterio/seleccion/20608765432/config.json`
- `estado-talento/20608765432-ensambladora-del-callao-sintetica/seleccion/2026-11/ficha.json`
- `estado-talento/20608765432-ensambladora-del-callao-sintetica/seleccion/2026-11/reporte-vacancy-status.md`
- `estado-talento/20608765432-ensambladora-del-callao-sintetica/corridas/salida-talent-setup.md`

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.