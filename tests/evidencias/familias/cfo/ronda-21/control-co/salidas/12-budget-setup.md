# /criterio-budget:budget-setup finanzas/900000001-distribuidora-control

## Listo: Distribuidora Control · presupuesto 2026

Como nadie podía responder, tomé la respuesta sugerida en cada pregunta a partir de los documentos.

- **Carpeta:** `finanzas/900000001-distribuidora-control`, la única candidata y ya marcada con `_CRITERIO_FINANZAS.txt`. No dejé otra marca.
- **Versión vigente:** la 2, de `10-aprobado/` (2026-06-30). La v1 la aprobó el acta 01 del 2026-01-20. La v2 sale del acta 05 (2026-06-28), que traslada 1.500.000 de Comercial · Publicidad a Comercial · Eventos.
- **Ficha:** registré dos actas (aprobación y traslado). También registré el compromiso del acta 06 (revisar el contrato de vigilancia). Y la declaración de Administración, que dice ir dentro del presupuesto.
- **Configuración:** `.criterio/presupuesto/900000001/config.json`.
  - Umbrales de ejemplo: 10 %, 95 % y 45 días.
  - Mapeo de cuentas: `00-referencia/mapeo-presupuesto.csv`.
  - Registros del PMO: `estado-pmo/records`, que existe y tiene `PRY-310.json`.
  - Estado: `estado-finanzas/900000001-distribuidora-control`.
- **Términos:** versión 1.6, aceptados a nombre de José Francisco Ñáñez el 2026-10-06. Los comprobantes en Markdown y PDF quedaron en `.criterio/terminos/`, con el nombre `aceptacion-criterio-budget-2.2.0-2026-10-06`.
- **Fechas de comité:** ningún documento las trae, así que quedó vacío.
- **Reloj:** no lo creé, porque en esta sesión nadie podía confirmar el permiso. Se corre a mano con `/criterio-budget:budget-wake`.

### Primer reporte de ejecución, con corte a 2026-09

El motor no marcó ninguna señal, ni problemas en la ficha. Siete de las ocho líneas van un 3,00 % por debajo de lo aprobado al corte. Nómina está en 0,00 %.

| Área | Línea | Al corte | Ejecutado | Comprometido | Disponible | Desviación |
|---|---|---|---|---|---|---|
| Administración | Mantenimiento | 9.000.000,00 | 8.730.000,00 | 300.000,00 | 2.970.000,00 | -270.000,00 |
| Administración | Servicios públicos | 13.500.000,00 | 13.095.000,00 | 450.000,00 | 4.455.000,00 | -405.000,00 |
| Comercial | Eventos | 7.500.000,00 | 7.275.000,00 | 300.000,00 | 2.925.000,00 | -225.000,00 |
| Comercial | Publicidad | 17.250.000,00 | 16.732.500,00 | 525.000,00 | 5.242.500,00 | -517.500,00 |
| Operaciones | Transporte | 15.750.000,00 | 15.277.500,00 | 525.000,00 | 5.197.500,00 | -472.500,00 |
| Tecnología | Licencias | 22.500.000,00 | 21.825.000,00 | 750.000,00 | 7.425.000,00 | -675.000,00 |
| Tecnología | PRY-310 | 27.000.000,00 | 26.190.000,00 | 900.000,00 | 8.910.000,00 | -810.000,00 |
| Personal | Nómina | 90.000.000,00 | 90.000.000,00 | 3.000.000,00 | 27.000.000,00 | 0,00 |

Los archivos quedaron en estos sitios:
- **Reporte completo:** `estado-finanzas/900000001-distribuidora-control/presupuesto/2026/reporte-variance-report.md`.
- **Salida de esta corrida:** `estado-finanzas/900000001-distribuidora-control/corridas/salida-budget-setup.md`. La corrida quedó registrada como `2026-10-06-budget-setup-1`.

**Cuándo vuelvo:** cuando llegue la contabilidad de un mes nuevo, antes de cada comité y una vez por semana para los compromisos.