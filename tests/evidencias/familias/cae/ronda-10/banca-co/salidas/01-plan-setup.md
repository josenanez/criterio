# /criterio-audit-plan:plan-setup auditoria/901777321-banco-andino-sintetico

Prudencia quedó lista sobre Banco Andino Sintético (901777321), y el periodo 2026-11 ya tiene su primera ficha y su reporte de cobertura.

**Lo que dejé hecho**
- **Configuración:** `.criterio/plan/901777321/config.json`. Los valores salen de la metodología y del estatuto:
  - ciclos de 12, 12, 24 y 36 meses;
  - riesgo alto desde Alto;
  - el comité de auditoría aprueba el plan;
  - evaluación de riesgos del 2025-09-15 y evaluación externa del 2021-03-31.
- **Términos:** la versión 1.6 quedó registrada a nombre de José Francisco Ñáñez, con fecha 2026-11-24. El comprobante está en `.criterio/terminos/aceptacion-criterio-audit-plan-1.7.0-2026-11-24.md` y `.pdf`.
- **Marca de la raíz y reloj:** no dejé la marca `_CRITERIO_AUDITORIA.txt` ni programé el reloj, porque en esta sesión nadie los autorizó. El reloj se corre a mano con `/criterio-audit-plan:plan-wake`.
- **Ficha:** el acta 07-2026 cancela TR-05 (Tesorería), aprobado por el comité de auditoría el 2026-07-15. Esa es la única aprobación que consta.

**Lo que muestra el reporte de cobertura**
- **R-06, pérdida de información de clientes (Crítico):** ningún trabajo del plan lo cubre.
- **Unidades sin trabajo:**
  - U-03, Tesorería, pasó su ciclo el 2025-03-10 y no está en el plan (624 días).
  - U-10, Canales físicos, no tiene trabajo registrado ni está en el plan.
- **Evaluación de riesgos:** del 2025-09-15, con 435 días, pasa el año que pide la norma 9.4.
- **Fraude:** el plan no lo considera y ningún documento dice por qué.
- **Otras señales del motor:** el total fue de 11. Las otras seis no entran en el reporte de cobertura; el motor las cuenta, pero este reporte no las lista:
  - TR-06 figura como agregado sin acta que lo apruebe.
  - Un riesgo de la matriz está asignado a una unidad que no está en el universo.
  - Falta un requisito temático.
  - La evaluación externa está vencida.
  - Un trabajo va atrasado.
  - Las horas del plan superan la capacidad.

La corrida quedó registrada como `2026-11-24-plan-setup-1`, y la salida completa está en `estado-auditoria/901777321-banco-andino-sintetico/corridas/salida-plan-setup.md`. El reporte está en `estado-auditoria/901777321-banco-andino-sintetico/plan/2026-11/reporte-plan-coverage.md`.

No hice preguntas a la persona. Qué se audita lo decide el responsable de auditoría con el consejo.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.