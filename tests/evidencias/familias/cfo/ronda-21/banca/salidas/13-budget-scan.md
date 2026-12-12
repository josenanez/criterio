# /criterio-budget:budget-scan 

Corrí `budget-scan` para Banco Andino (corte 2026-09) y encontró 7 señales. La corrida quedó registrada como `2026-10-06-budget-scan-1`.

No había archivos nuevos ni cambiados desde la corrida anterior. Las tres actas y el correo de Administración ya estaban en la ficha, así que no la modifiqué. Los términos estaban vigentes (versión 1.6, aceptada el 2026-10-06 a nombre de José Francisco Ñáñez), por lo que no hubo que registrar nada nuevo.

Las 7 señales:

1. **INV-04:** ejecutó 60.000.000,00 sin valor aprobado ni acta que lo apruebe (`capex_without_approval`).
2. **Administración:** dice estar dentro del presupuesto, pero Servicios públicos no lo sostiene, con 4.050.000,00 de diferencia (`declared_vs_evidence`).
3. **INV-01:** ejecutó 910.000.000,00 sobre 800.000.000,00 aprobados, sin acta que apruebe la diferencia de 110.000.000,00 (`capex_over_approved`).
4. **Operaciones · Transporte:** cambió 4.800.000,00 entre la v1 y la v2 sin acta que lo apruebe (`transfer_without_approval`).
5. **Tecnología · Licencias:** cambió -4.800.000,00 entre la v1 y la v2 sin acta que lo apruebe (`transfer_without_approval`).
6. **Administración · Servicios públicos:** ejecutó 31.050.000,00 contra 27.000.000,00 aprobados al corte, +15,0 % (`variance_over_threshold`).
7. **PRY-310:** la ficha del proyecto dice 64.800.000,00 y el área tiene asignado 72.000.000,00, una diferencia de -7.200.000,00 (`project_budget_mismatch`).

El traslado del acta 05 (3.000.000,00 de Comercial · Publicidad a Comercial · Eventos) no aparece como señal. Las señales 4 y 5 son otros cambios entre versiones que ese acta no cubre.

El reporte completo está en `estado-finanzas/900123456-banco-andino/presupuesto/2026/reporte-budget-scan.md`. Lo que mostré, con dos líneas de contexto antes del encabezado, quedó en `estado-finanzas/900123456-banco-andino/corridas/salida-budget-scan.md`.

La única pregunta pendiente era la versión aprobada. Tomé la respuesta ya registrada en la ficha: la v2 (2026-06-30), que viene del traslado del acta 05. La v1 la aprueba el acta 01.