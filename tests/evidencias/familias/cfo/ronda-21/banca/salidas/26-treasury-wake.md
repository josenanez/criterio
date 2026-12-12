# /criterio-treasury:treasury-wake 

No hay nada pendiente para la entidad 900123456 con fecha 2026-10-06: el motor devolvió `callado: true`, sin tareas ni peticiones, y los términos están vigentes. No generé ningún reporte.

La primera llamada, `despertar --registrar`, no acepta `--today`. Usó la fecha real del sistema, 2026-12-12, y con ella marcó pendientes `treasury-scan` y `debt-watch` por una obligación que entra en la ventana de vencimiento. Esa corrida quedó registrada con esa fecha. Con la fecha de prueba no toca nada, así que no corrí ningún otro comando.