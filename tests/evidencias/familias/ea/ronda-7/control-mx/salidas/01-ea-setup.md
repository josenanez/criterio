# /criterio-assistant:ea-setup direccion/direccion-general

Quedó instalada la oficina de Dirección general de Plásticos Control, pero las fichas de sesiones y correos todavía no existen. Por eso el reporte de agenda dice «Nada abierto». Eso refleja que no hay fichas, no que no haya nada abierto.

**Lo que se hizo**
- **Carpeta:** `direccion/direccion-general`, la única candidata. Contiene 25 archivos: la agenda del 2026-10-25, cuatro sesiones de dos órganos y cinco correos.
- **Configuración:** quedó en `.criterio/direccion/direccion-general/config.json`, con todas las respuestas tomadas de los documentos de `00-referencia/`.
  - **Oficina:** Dirección general, asiste Lucía Cárdenas; país MX; zona horaria America/Mexico_City; correo de la oficina presidencia@controlmx.test.
  - **Umbrales:** los de `config.example.json`.
  - **Topes de viaje:** Alojamiento 200 y Alimentación 60, de la política de viajes.
  - **Estado:** `estado-direccion/direccion-general`.
  - **Rostrum:** no se publica.
- **Términos:** José Francisco Ñáñez aceptó los términos 1.6 (familia 1.7.0) con fecha 2026-10-26. Los comprobantes están en `.criterio/terminos/aceptacion-criterio-assistant-1.7.0-2026-10-26.md` y `.pdf`.
- **Marca:** dejé `_CRITERIO_DIRECCION.txt` en la carpeta de la oficina, tomando el sí como respuesta sugerida.
- **Reloj:** no creé ninguna tarea programada, porque no hubo un sí explícito. Se corre a mano con `/criterio-assistant:ea-wake`.

**Lo que el reporte sí muestra** (`estado-direccion/direccion-general/reporte-ea-agenda.md`)
- **Agenda:** 11 entradas del 2026-10-26 al 2026-11-09. La sesión de la junta es el 2026-10-29 de 14:00 a 17:00.
- **Sesiones:** el comité de dirección del 2026-10-19 y el consejo del 2026-10-29 no tienen acta. Ese es el estado de las carpetas, no una evaluación de las fichas.

**Lo que falta**
- **Fichas:** no corrí la extracción de `/criterio-assistant:ea-scan`, así que el motor marca tres sesiones y tres correos sin ficha. Sin ellas no hay cruces, ni sesiones sin material, ni compromisos vencidos. Corre `/criterio-assistant:ea-scan` y luego `/criterio-assistant:ea-agenda`.
- **Borradores:** `90-borradores/LEEME.txt` no lleva «BORRADOR» en el nombre y el motor lo marca. No lo toqué.

La corrida quedó registrada como `2026-10-26-ea-setup-1`. Lo que te mostré está guardado en `estado-direccion/direccion-general/corridas/salida-ea-setup.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.