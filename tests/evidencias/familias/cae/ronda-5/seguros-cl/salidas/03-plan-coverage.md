# /criterio-audit-plan:plan-coverage 

Corrí `/plan-coverage` para Seguros Cordillera del Sur Sintéticos (96834567-2), periodo 2026-11, con fecha de corte 2026-11-24. Los términos 1.6 ya estaban vigentes, así que no registré ninguna aceptación nueva.

El motor dejó seis señales por atender:

1. **R-06, pérdida de información de clientes (Crítico):** ningún trabajo del plan lo cubre.
2. **U-03, Tesorería:** su ciclo de 24 meses venció el 2025-03-10 y no está en el plan. Lleva 624 días vencida.
3. **U-10, Canales físicos:** no tiene ningún trabajo registrado ni está en el plan. Su ciclo es de 36 meses.
4. **Evaluación de riesgos:** es del 2025-09-15 y tiene 435 días, 70 más del año que pide la norma 9.4.
5. **Riesgo de fraude:** el plan no lo considera ni dice por qué (norma 9.4).
6. **Programas de cumplimiento y ética:** el plan no los considera ni dice por qué (norma 9.4). El gobierno de TI sí está considerado.

El resto de la matriz sí está cubierto: R-01 a R-04 tienen trabajo en el plan, y R-05 es de riesgo medio.

El reporte completo está en `estado-auditoria/96834567-2-seguros-cordillera-del-sur-sinteticos/plan/2026-11/reporte-plan-coverage.md`. Guardé la salida en `corridas/salida-plan-coverage.md` como copia exacta del reporte, y la corrida quedó registrada con el id `2026-11-24-plan-coverage-1`.

Qué se audita lo decide el responsable de auditoría con el consejo; el reporte solo dice qué queda sin cubrir. No hubo preguntas que responder.