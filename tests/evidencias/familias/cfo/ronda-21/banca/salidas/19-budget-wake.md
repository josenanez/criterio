# /criterio-budget:budget-wake 

Hoy tocaban `budget-scan`, `variance-report` y `forecast` de Banco Andino (900123456). El motivo es que hay contabilidad nueva de 2026-01 a 2026-08. Los términos ya estaban vigentes y no había peticiones abiertas. Los tres comandos corrieron con corte 2026-08, y el barrido no encontró documentos nuevos ni cambiados.

**Ejecución contra aprobado (3 señales):**
1. **Declaración de Administración:** el área se reporta dentro del presupuesto, pero la línea Servicios públicos no lo sostiene, con 3.600.000,00 de diferencia. Cita: `correo-administracion.md`.
2. **Servicios públicos:** se ejecutó 27.600.000,00 contra 24.000.000,00 aprobado al corte (+15,0 %). Cita: `presupuesto-2026-v2-2026-06-30.csv` fila 2.
3. **PRY-310:** la ficha del proyecto dice 64.800.000,00 y el área tiene asignado 72.000.000,00 (-7.200.000,00). Citas: `PRY-310.json` y `presupuesto-2026-v2-2026-06-30.csv` fila 7.

**Proyección al cierre:** para Servicios públicos, con 36.000.000,00 aprobado, al ritmo da 41.400.000,00 y al plan 39.600.000,00. El área proyecta 35.280.000,00. El comando de proyección no deja nada abierto.

Los informes completos del motor están en `presupuesto/2026/reporte-variance-report.md` y `reporte-forecast.md`. Dejé lo mostrado en `estado-finanzas/900123456-banco-andino/corridas/salida-budget-wake.md`.

Registré las corridas de `budget-scan`, `variance-report`, `forecast` y `budget-wake` con `--caso 2026-08`. Las llamadas que aceptan fecha llevaron `--today 2026-10-06`.

Hay un pendiente: ejecuté el barrido con `inventario` pero no leí la skill `finance-intake`. No hubo documentos nuevos que clasificar.