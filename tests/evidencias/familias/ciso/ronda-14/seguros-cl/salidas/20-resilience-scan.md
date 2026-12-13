# /criterio-resilience:resilience-scan 

Los términos estaban vigentes y no hubo que registrar la aceptación. La ficha de 2026-10 ya traía los 6 incidentes, las 3 revisiones y las 4 pruebas, así que no llevé nada nuevo. El motor dejó `record_issues` vacío, calculó 9 señales y generó el reporte. La corrida quedó registrada como `2026-10-15-resilience-scan-1` con 9 hallazgos.

Las 9 señales son:
- **Notificaciones (2):** INC-SEG-103 avisó a la Comisión para el Mercado Financiero 6 horas después del plazo de 24 horas. En INC-SEG-104 la matriz pide avisar a los clientes y la ficha no registra el aviso.
- **Contención (2):** INC-SEG-102 se contuvo en 18 horas, con un plazo de 12. INC-SEG-106 no tiene contención registrada.
- **Intrusión sin detectar (1):** en INC-SEG-103 pasaron 76 días entre la primera evidencia y la detección, con un umbral de 30.
- **Revisión posterior (1):** INC-SEG-105 se cerró sin revisión dentro de los 14 días de la política.
- **Pruebas vencidas (3):** la recuperación del centro de datos alterno, la restauración del correo corporativo y la restauración de la base de clientes. Esta última no tiene ninguna prueba registrada.

El inventario marca las 3 revisiones de `80-revisiones/` como fuera de lugar: irían en `70-incidentes/`. El reporte no menciona esto; lo añadí yo en el texto que precede al encabezado de `salida-resilience-scan.md`.

No abrí las credenciales, las llaves ni los respaldos excluidos: `credenciales-vpn.txt`, `servidor-web.pem` y `respaldo-correo-2026-06-20.zip`.

El reporte completo está en `estado-seguridad/965123456-seguros-del-sur-sinteticos/resiliencia/2026-10/reporte-resilience-scan.md`.