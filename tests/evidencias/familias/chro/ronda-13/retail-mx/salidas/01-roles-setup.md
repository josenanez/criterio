# /criterio-roles:roles-setup talento/tba110315k21-tiendas-del-bajio-sinteticas

Norma quedó instalada sobre Tiendas del Bajío Sintéticas (TBA110315K21) y procesó los 4 perfiles de cargo. Salieron 4 señales en la revisión de perfiles (`profile-check`). No hubo preguntas: en esta prueba sin interfaz tomé cada respuesta de los documentos.

**Configuración:** quedó en `.criterio/perfiles/tba110315k21/config.json`. Estos son los valores que fijé y de dónde salen:
- **Entidad y periodo:** México, MXN, periodo 2026-11.
- **Estándar:** O*NET 31.0, con el umbral de importancia en 3,5, según la política de selección.
- **Revisión:** cada 12 meses, también según la política de selección.
- **Diferencia entre pares:** 30 %, según la política de compensación.
- **Equivalencia de estudios:** Secundaria = CINE 2 y Licenciatura = CINE 6. Esta es una propuesta mía a partir de los perfiles: no aparece en ningún documento.
- **Requisitos prohibidos:** edad, sexo, estado civil, fotografía y apariencia.

**Términos:** José Francisco Ñáñez los aceptó (versión 1.6, fecha 2026-11-16). El comprobante en Markdown y PDF quedó en `.criterio/terminos/aceptacion-criterio-roles-1.8.0-2026-11-16.md` y `.pdf`.

**Marca y reloj:** no dejé la marca `_CRITERIO_TALENTO.txt` ni programé la tarea diaria, porque nadie podía autorizarlas. La revisión diaria se corre a mano con `/criterio-roles:roles-wake`.

**Cargas que armé yo:** escribí la ficha del periodo (`ficha.json`) a mano desde los 4 documentos. Los nombres de destrezas del estándar (por ejemplo «Active Listening» para «Escucha activa») los asocié yo; conviene que alguien los confirme.

**Señales del reporte de perfiles:**
- **PT-04 Almacenista:** no tiene código de ocupación.
- **PT-01 Cajero de tienda:**
  - Su revisión venció hace 310 días (tocaba el 2026-01-10).
  - Le falta «Customer and Personal Service», que el estándar asocia a su ocupación.
  - El requisito R3 «Buena presencia» no se apoya en ninguna tarea.

**Otras señales (10 en total):** además de las 4 anteriores, el motor marcó 4 requisitos que la política no permite pedir, un perfil sin banda salarial, un solapamiento de perfiles y una destreza indispensable que falta. Los dos primeros requisitos prohibidos que identifiqué son «Profesar la religión católica» (PT-03) y «Mujer entre 20 y 30 años» (PT-04); los otros dos, y el resto de esas señales, salen en los reportes de `profile-language`, `profile-map` y `salary-check`, que no corrí.

**Archivos en `estado-talento/tba110315k21-tiendas-del-bajio-sinteticas/`:**
- `perfiles/2026-11/reporte-profile-check.md`
- `corridas/salida-roles-setup.md`

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.