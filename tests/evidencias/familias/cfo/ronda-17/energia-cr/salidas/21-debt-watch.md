# /criterio-treasury:debt-watch 

Términos vigentes: José Francisco Ñáñez los aceptó el 2026-10-06 (versión 1.6), así que no había nada que registrar. El reporte es del periodo 2026-09, con corte al 2026-09-30.

**Qué atender**
1. **Vencimiento en 20 días.** El crédito de tesorería con Banco del Norte vence el 2026-10-26. Su saldo es 360.000.000,00 (fuente: `00-referencia/registro-deuda.csv`, fila 2).
2. **Covenant en riesgo.** La razón corriente del crédito de tesorería es 3.03 contra un límite de >= 2.88. Se calculó desde el balance de 2026-09 (fuente: `00-referencia/covenants.xlsx`, fila 2).

**Lo que cumple**
- El endeudamiento es 0.33 contra un límite de <= 0.66, y cumple.
- La inversión a término en Banco del Sur, por 135.000.000,00, vence el 2027-04-24, en 200 días.

Todo lo que llegó se procesó y el motor no hizo preguntas. Si conviene renegociar, refinanciar o cubrir lo decide una persona; Áurea no lo recomienda.

La corrida quedó registrada como `2026-10-06-debt-watch-1`, con 3 hallazgos. Lo que te mostré quedó en `estado-finanzas/3101778341-generadora-eolica-de-guanacaste-sintetica/corridas/salida-debt-watch.md`. El reporte del motor debería estar en `estado-finanzas/.../tesoreria/2026-09/reporte-debt-watch.md`, pero no verifiqué que ese archivo exista. El texto de `salida-debt-watch.md` lo copié a mano de la salida del motor.