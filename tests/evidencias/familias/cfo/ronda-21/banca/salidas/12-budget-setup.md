# /criterio-budget:budget-setup finanzas/900123456-banco-andino

## Listo: Banco Andino (900123456), presupuesto 2026

**Lo que miré:** 2 versiones del presupuesto (v1 y v2), contabilidad de 2026-01 a 2026-09 y 3 actas.
**Versión aprobada:** la 2, que es la más reciente de `10-aprobado/`. Las actas que la respaldan son:
- `acta-01-aprobacion.docx`: aprueba la v1 el 2026-01-20.
- `acta-05-traslado.md`: aprueba el traslado de 3.000.000 de Publicidad a Eventos el 2026-06-28.

**Términos:** aceptados a nombre de José Francisco Ñáñez para la versión 1.6. El comprobante quedó en `.criterio/terminos/aceptacion-criterio-budget-2.2.0-2026-10-06.md` y `.pdf`.

No hubo nadie a quien preguntar, así que tomé las respuestas de los documentos:
- **Carpeta:** ya tenía la marca `_CRITERIO_FINANZAS.txt`, así que no escribí nada nuevo en ella.
- **Gasto:** tomé el prefijo 51, que sale del mapeo de cuentas.
- **Umbrales:** usé los del ejemplo (10 %, 95 % y 45 días).
- **Comité:** no puse fechas, porque ningún documento las trae.
- **PMO:** apunté los registros a `estado-pmo/records`.
- **Estado:** quedó en `estado-finanzas/900123456-banco-andino`.

La configuración está en `.criterio/presupuesto/900123456/config.json`. Escribí la ficha de actas en `estado-finanzas/900123456-banco-andino/presupuesto/2026/ficha.json`.

### Ejecución contra aprobado, corte 2026-09
Lo que hay que atender:
1. **Administración se declara dentro del presupuesto** (`declared_vs_evidence`), y la línea Servicios públicos no lo sostiene.
2. **Servicios públicos se pasó del umbral** (`variance_over_threshold`). Ejecutó 31.050.000,00 contra 27.000.000,00 aprobado al corte, un +15,0 % (4.050.000,00).
3. **El proyecto PRY-310 no cuadra** (`project_budget_mismatch`). Su ficha dice 64.800.000,00 y el área tiene asignado 72.000.000,00, una diferencia de -7.200.000,00.

El resto de las líneas está entre -3,00 % y 0,00 % de desviación. El reporte completo con la tabla por área y línea está en `estado-finanzas/900123456-banco-andino/presupuesto/2026/reporte-variance-report.md`.

**Cuando vuelva:** cuando llegue la contabilidad de un mes nuevo, antes de cada comité y una vez por semana para los compromisos. No creé tarea programada; se corre a mano con `/criterio-budget:budget-wake`.

Dejé la corrida registrada en `estado-finanzas/900123456-banco-andino/corridas/salida-budget-setup.md`.