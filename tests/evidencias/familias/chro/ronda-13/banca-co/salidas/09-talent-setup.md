# /criterio-talent:talent-setup talento/901555123-banco-cordillera-sintetico

Cándido quedó instalado sobre Banco Cordillera Sintético (901555123), pero la ficha de las hojas de vida está sin hacer. Convertí a texto 37 de los 39 documentos de candidatos; los otros 2 son fotos y no se procesan. El motor avisa en 37 líneas «no está en la ficha». Eso lo hace `/criterio-talent:talent-scan`, que no corrí aquí.

- **Configuración:** `.criterio/seleccion/901555123/config.json`, con la validación sin problemas.
- **Valores tomados de los documentos:**
  - Plazo de cobertura de una vacante: 45 días.
  - Conservación de datos: 180 días.
  - Canales mínimos: 2.
  - Estándar: CUOC.
  - Periodo: 2026-11.
  - Publicar en Rostrum: no.
- **Días de respuesta al candidato:** el procedimiento no los dice, así que no los puse.
- **Términos:** versión 1.6, registrados a nombre de José Francisco Ñáñez con fecha 2026-11-16. El comprobante en Markdown y PDF está en `.criterio/terminos/`.
- **Fotos:** `CAN-102/foto.jpg` y `CAN-106/foto.jpg` quedaron sin usar.
- **Marca y reloj:** no dejé la marca `_CRITERIO_TALENTO.txt` ni programé el reloj, porque nadie dio un sí explícito. A mano se corre con `/criterio-talent:talent-wake`.
- **Señales (5):**
  - 1 credencial no encontrada.
  - 1 pregunta protegida en una entrevista.
  - 1 vacante con un solo canal.
  - 2 vacantes abiertas pasado el plazo:
    - VAC-01: venció el 2026-09-15; pasaron 62 días, a cargo de Lucía Paredes.
    - VAC-04: venció el 2026-09-29, con plazo propio de 90 días; pasaron 48 días, a cargo de Andrés Mora.

El reporte quedó en `estado-talento/901555123-banco-cordillera-sintetico/seleccion/2026-11/reporte-vacancy-status.md`. La salida completa está en `estado-talento/901555123-banco-cordillera-sintetico/corridas/salida-talent-setup.md`, y la corrida quedó registrada como `2026-11-16-talent-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.