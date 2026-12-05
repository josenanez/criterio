# /criterio-talent:talent-setup talento/1792345678001-almacenes-del-pacifico-sinteticos

Cándido quedó instalado para Almacenes del Pacífico Sintéticos (1792345678001, EC). Corrí el flujo hasta la primera ficha del periodo 2026-11 y registré la corrida. El reporte de vacantes salió, pero los perfiles todavía no los ha procesado Norma. Por eso los candidatos no se contrastan requisito por requisito.

**Configuración** (`.criterio/seleccion/1792345678001/config.json`)
- **Plazos, de la política de selección:** una vacante se cubre en 30 días y los datos de un candidato se conservan 120 días.
- **Canales:** el procedimiento pide al menos 2 por vacante.
- **Plazo de respuesta al candidato:** los documentos no lo dicen y no lo fijé.
- **Estándar:** O*NET.
- **Publicación en Rostrum:** no.
- **Términos:** la versión 1.6 queda aceptada a nombre de José Francisco Ñáñez, con fecha 2026-11-16. El comprobante está en `.criterio/terminos/aceptacion-criterio-talent-1.7.0-2026-11-16.md` y en el mismo nombre con `.pdf`.
- **Marca `_CRITERIO_TALENTO.txt`:** no la dejé, porque no hubo quién la autorizara.
- **Reloj:** no creé la tarea programada. Se corre a mano con `/criterio-talent:talent-wake`.

**Primera ficha**
- **Archivos procesados:** de 29 archivos de candidatos, convertí 27. Las 2 fotos (CAN-602 y CAN-606) no se abren y quedan como datos protegidos.
- **Ficha:** tiene 10 candidatos. El motor calculó 13 señales, entre ellas:
  - 2 vacantes pasadas de plazo;
  - 2 candidatos sin autorización de datos;
  - 2 empleos con fechas que no coinciden con su certificado;
  - 3 con datos protegidos recibidos.
- **Vacantes pasadas de plazo, según el reporte** (`seleccion/2026-11/reporte-vacancy-status.md`):
  - VAC-51 pasó el plazo hace 32 días (venció el 2026-10-15).
  - VAC-54 lo pasó hace 16 días (venció el 2026-10-31).
- **Sin procesar:** 3 vacantes (VAC-51, VAC-52 y VAC-53), por la falta de perfiles procesados por Norma.

**Dos cosas que debes saber**
- La ficha la armé a mano desde las hojas de vida y los perfiles, con un script en el scratchpad. Los requisitos como "buena presencia" o "profesar la religión católica" no tienen evidencia en la ficha.
- Corregí un error mío: la ficha citaba un diploma de CAN-602 que no existe en su carpeta, y lo dejé como no entregado.

La salida completa quedó en `estado-talento/1792345678001-almacenes-del-pacifico-sinteticos/corridas/salida-talent-setup.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.