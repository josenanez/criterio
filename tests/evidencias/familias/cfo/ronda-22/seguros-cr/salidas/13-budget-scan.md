# /criterio-budget:budget-scan 

Corrí `budget-scan` para Aseguradora del Pacífico Central (3101516239), corte 2026-09. Salieron 5 señales.

Los términos ya estaban vigentes (versión 2.4.2), así que no hizo falta registrar una aceptación nueva. No había archivos nuevos ni cambiados entre las 72 entradas del inventario. Las 3 actas de `40-actas/` se convirtieron sin problema, y la ficha ya las recogía con su cita, así que no la modifiqué.

Las señales que calculó el motor son estas:

1. **Administración · Servicios públicos:** el área dice que está dentro del presupuesto, pero lo ejecutado (34.155.000,00) supera lo aprobado al corte (29.700.000,00) en +15,0 %.
2. **Operaciones · Transporte:** cambió 5.280.000,00 entre la versión 1 y la 2 del presupuesto sin un acta que lo apruebe.
3. **Tecnología · Licencias:** cambió -5.280.000,00 entre las mismas versiones, también sin acta.
4. **Administración · Servicios públicos:** la ejecución se aparta del presupuesto más del porcentaje configurado, por 4.455.000,00. Es la misma desviación de la señal 1, vista desde el umbral.
5. **Operaciones · Transporte:** la proyección del área es del 2026-07-15, hace 83 días, y está vencida.

No hay responsable por área ni fecha del próximo comité en los documentos. Lo dije como «no encontrado» en la ficha y en el reporte.

El reporte quedó en `estado-finanzas/…/presupuesto/2026/reporte-budget-scan.md`. La salida completa está en `corridas/salida-budget-scan.md`, y la corrida quedó registrada como `2026-10-06-budget-scan-1`.