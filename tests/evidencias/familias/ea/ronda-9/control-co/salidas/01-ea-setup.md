# /criterio-assistant:ea-setup direccion/gerencia-general

Ofelia quedó configurada para la oficina de Gerencia general (Distribuidora Control), y los términos 1.6 están aceptados a nombre de José Francisco Ñáñez con fecha 2026-10-26. Como la sesión no tenía interfaz, tomé las respuestas de los documentos y no hice ninguna pregunta.

- **Configuración:** está en `.criterio/direccion/gerencia-general/config.json`.
  - Sara León asiste a la oficina, con el correo `presidencia@control.test` y la zona horaria America/Bogota.
  - Los topes de viaje salen de la política de viajes: Alojamiento 200 y Alimentación 60.
  - Los umbrales son los de `config.example.json`, no publica en Rostrum y el informe va en español.
  - El estado se guarda en `estado-direccion/gerencia-general`.
- **Comprobante de los términos:** quedó en `.criterio/terminos/aceptacion-criterio-assistant-1.9.0-2026-10-26.md` y `.pdf`.
- **Marca de carpeta:** no dejé `_CRITERIO_DIRECCION.txt`, porque nadie la autorizó.
- **Reloj:** no lo creé, porque pide un sí explícito. Se puede correr a mano con `/criterio-assistant:ea-wake`.
- **Primer reporte de agenda:** cubre del 2026-10-26 al 2026-11-09 y dice "Nada abierto". Esa conclusión es parcial, porque el motor no pudo procesar varios documentos:
  - Tres sesiones sin ficha: comite-de-gerencia 2026-09-21 y 2026-10-19, y junta-directiva 2026-09-24.
  - Tres correos sin ficha: los de 2026-10-08, 2026-10-12 y 2026-10-21.
  - `90-borradores/LEEME.txt`, que no lleva «BORRADOR» en el nombre.

  Hay que correr `/criterio-assistant:ea-scan` para que el reporte quede completo. Lo dejé en `estado-direccion/gerencia-general/reporte-ea-agenda.md`.
- **Corrida:** quedó registrada como `2026-10-26-ea-setup-1`, con la salida en `estado-direccion/gerencia-general/corridas/salida-ea-setup.md`.