# /criterio-assets:assets-wake 

Hoy tocaba `assets-scan`, por documentos nuevos o la revisión semanal. Lo corrí. El inventario no trae documentos nuevos ni cambiados, y no había peticiones abiertas. Los términos ya estaban vigentes, así que no hizo falta registrar la aceptación.

Para llevar a la ficha creé `activos/2026-11/ficha.json`. Copié las 2 excepciones y los 5 niveles de servicio de la ficha de 2026-10. Comprobé que las dos actas y los contratos que revisé dicen lo mismo. No usé `--registrar` en el reporte, y `assets-scan` quedó registrado con la corrida del paso final.

El reporte de `assets-scan` para 2026-11 marca 12 señales abiertas:
- **Licencias en uso por encima de las compradas (3):** herramienta de analítica, diseño gráfico y gestor de proyectos.
- **Activos en producción sin soporte del fabricante y sin excepción vigente (3):**
  - A-310.
  - A-330.
  - A-320, cuya excepción venció el 2026-09-30.
- **Licencias pagadas sin uso por encima del 15 % que tolera la política (3):** antivirus de escritorio, videoconferencia y firma electrónica.
- **Activos sin dueño (3):** A-210, A-220 y A-230.

No se pudo procesar el cumplimiento de los cinco proveedores. El archivo de cumplimiento es `cumplimiento_sla_2026-10.xlsx` y no trae valores de 2026-11.

Las dos corridas quedaron registradas: `2026-11-25-assets-scan-2` y `2026-11-25-assets-wake-1`.

Archivos en `estado-tecnologia/30715192843-aseguradora-del-rio-de-la-plata-sintetica/`:
- activos/2026-11/reporte-assets-scan.md
- corridas/salida-assets-wake.md