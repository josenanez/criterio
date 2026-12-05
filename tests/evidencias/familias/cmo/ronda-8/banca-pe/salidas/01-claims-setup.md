# /criterio-claims:claims-setup mercadeo/20603335551-banco-altiplano-sintetico

Lucía quedó instalada sobre Banco Altiplano Sintético (20603335551, PE, PEN). La primera ficha, del periodo 2026-10, ya está hecha, con 20 hallazgos en total. El reporte `claim-check` solo detalla 6 de ellos.

**Cómo quedó**
- **Configuración:** `.criterio/piezas/20603335551/config.json`. Tomé la única carpeta candidata, el periodo 2026-10 y las tolerancias de la política (5 % de presupuesto y 2 % de diferencia con la plataforma). Publicar en Rostrum quedó en sí, por omisión.
- **Términos:** la versión 1.6 quedó aceptada a nombre de José Francisco Ñáñez, fecha 2026-11-25. El comprobante está en `.criterio/terminos/aceptacion-criterio-claims-1.6.0-2026-11-25.md` y `.pdf`.
- **Marca `_CRITERIO_MERCADEO.txt`:** no la dejé. Es la única pregunta que tomé como "no", porque no la autorizó nadie.
- **Reloj:** no lo creé, porque nadie dio el sí. Se corre a mano con `/criterio-claims:claims-wake`.
- **Ficha:** `estado-mercadeo/20603335551-banco-altiplano-sintetico/piezas/2026-10/ficha.json`, con 14 afirmaciones y 4 promociones, todas con su cita al documento original.

**Qué encontró el reporte `claim-check`**
- **Sin soporte:** P-03, P-12 y P-13 no tienen soporte en la carpeta de soportes.
- **Comparativas sin fuente ni fecha en la pieza:** P-02, P-22 y P-23.

**Lo que `compute` encontró además** (no está en el reporte `claim-check`):
- 3 piezas publicadas sin aprobación.
- 3 bases de contactos sin autorización.
- 3 piezas con creadores sin identificarse como publicidad.
- 3 promociones sin condiciones completas.
- 1 precio publicado que difiere de la tarifa.
- 1 precio publicado sin tarifa.

Esos tienen su propio comando (`approval-check`, `promo-check`, `price-check`). La decisión sobre cada uno es de legal y del área de mercadeo.

**Mi criterio en la ficha**
- Asigné como soporte el documento que trata de lo mismo. Para P-01 y P-04 usé `tiempos_de_entrega.xlsx`. Si legal considera que no basta, lo decide legal.
- Dejé vacía la fecha de fin de las promociones Cumpleaños y Puntos dobles, porque sus bases no la dicen.
- Marqué `conditions` como falso en Regreso a clases, porque sus bases no dicen modo ni lugar.

Dos tropiezos menores: mi primera ficha tenía mal el formato de `questions` y el reporte falló, así que lo corregí y lo volví a correr. Además, `openpyxl` no pudo abrir `tiempos_de_entrega.xlsx`, y lo leí desde el caché del motor.

La salida completa quedó en `estado-mercadeo/20603335551-banco-altiplano-sintetico/corridas/salida-claims-setup.md`, y la corrida quedó registrada (`2026-11-25-claims-setup-1`). El reporte está en `.../piezas/2026-10/reporte-claim-check.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.