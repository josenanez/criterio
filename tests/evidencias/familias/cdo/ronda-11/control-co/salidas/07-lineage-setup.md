# /criterio-data-quality:lineage-setup datos/901666888-banco-control-de-datos-sintetico

Ariadna quedó instalada sobre Banco Control de Datos Sintético (901666888, CO). Las 4 cifras del informe de junta de octubre coinciden con su fuente dentro de la tolerancia de 0,5 %.

- **Configuración:** quedó en `.criterio/calidad/901666888/config.json`. Tomé estas respuestas de los documentos:
  - **Periodo:** 2026-11.
  - **Tolerancia:** 0,5 %, de la política de datos aprobada el 2024-06-30.
  - **Rostrum:** publicar, porque la política no dice otra cosa.
  - **Estado:** `estado-datos/901666888-banco-control-de-datos-sintetico`.
  - **Marca `_CRITERIO_DATOS.txt`:** no la dejé, porque nadie la autorizó.
- **Términos:** versión 1.6, aceptados por José Francisco Ñáñez con fecha 2026-11-25. El comprobante en Markdown y PDF quedó en `.criterio/terminos/aceptacion-criterio-data-quality-1.7.0-2026-11-25.md` y `.pdf`.
- **Ficha:** procesé `20-informes/informe_junta_2026-10.pdf` y llevé a la ficha 4 cifras, todas con corte 2026-10-31. Son Cartera vencida, Clientes activos, Ventas netas y Margen operacional.
- **Reporte:** quedó en `calidad/2026-11/reporte-figure-check.md`. Ventas netas trae 9.420.000.000 en el informe y 9.400.000.000 en la fuente; el motor la da por coincidente. No hay nada abierto ni señales, y todo lo que llegó se procesó.
- **Reloj:** sin reloj, porque no hubo un sí explícito. Se corre a mano con `/criterio-data-quality:lineage-wake`.
- **Corrida:** quedó registrada como `2026-11-25-lineage-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.