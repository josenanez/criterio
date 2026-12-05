# /criterio-campaigns:campaigns-setup mercadeo/ccm220101zz9-consumo-control-de-mercadeo-sintetico

Próspero quedó instalado sobre Consumo Control de Mercadeo Sintético (ccm220101zz9, MX, MXN), con la primera ficha de 2026-10 y el reporte `budget-check` hechos. Ese reporte no deja nada abierto: ninguna campaña se pasó de su presupuesto más allá de la tolerancia. Las demás comprobaciones (resultados contra la plataforma, atribución, facturas) las traen sus propios comandos; no las corrí.

- **Carpeta:** `mercadeo/ccm220101zz9-consumo-control-de-mercadeo-sintetico`, la única candidata. Dejé en ella la marca `_CRITERIO_MERCADEO.txt`.
- **Política (sin preguntas):** `00-politica/politica_de_publicidad.pdf` fija el presupuesto en +5 %, el resultado contra la plataforma en 2 % y la atribución a la última interacción. Publicar en Rostrum quedó en sí, por omisión, porque la política no dice otra cosa.
- **Términos:** la versión 1.6 queda aceptada a nombre de José Francisco Ñáñez, con fecha 2026-11-25. Los comprobantes (Markdown y PDF) están en `.criterio/terminos/`.
- **Primera ficha:** llevé los 3 resultados del informe de octubre (C-01, C-03 y C-04), con corte al 2026-10-31.
- **Reloj:** quedó sin tarea programada, porque esta sesión no recibió un sí explícito. Se corre a mano con `/criterio-campaigns:campaigns-wake`.
- **Registro de la corrida:** `2026-11-25-campaigns-setup-1`.

La configuración está en `.criterio/campanas/ccm220101zz9/config.json` y el reporte en `estado-mercadeo/ccm220101zz9-consumo-control-de-mercadeo-sintetico/campanas/2026-10/reporte-budget-check.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.