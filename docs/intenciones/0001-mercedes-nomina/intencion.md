# 0001 · Mercedes, el agente de nómina de la familia CHRO

Primera intención escrita con el marco base de desarrollo con agentes (piloto aprobado por José el 15-dic-2026).

**Pedido (palabras de José).** El pedido original se hizo en el chat y no quedó guardado al pie de la letra. Quedan sus aprobaciones del 14-dic-2026: «Aprobado así» (las 11 señales y los 6 comandos), «Un agente nuevo», «Primero CO, EC y PE», el nombre «Mercedes» y «aprobado».

**Problema que resuelve.** La familia CHRO revisa la selección y los perfiles de cargo, pero no la nómina. Ahí la empresa arriesga multas y reclamos: aportes mal liquidados, prestaciones pagadas tarde o mal calculadas, recargos y horas extra fuera de la ley, planillas presentadas fuera de plazo.

**Resultado esperado.** Un agente nuevo, Mercedes (plugin `criterio-payroll`), que procesa la exportación de nómina de la empresa y entrega hallazgos con su norma. Lleva 11 señales y 6 comandos de revisión. Empieza por Colombia, Ecuador y Perú. Solo calcula con reglas verificadas en fuente oficial; las demás quedan como no procesadas, con su norma.

**Restricciones.**
- Las reglas de las decisiones 0001 a 0039, en especial la eficiencia por comando (0039).
- Ninguna regla sin fuente oficial; ninguna cifra sin su fuente.
- Brasil, Chile, México y Panamá quedan para la versión siguiente.

**Cómo sabremos que funcionó.**
- `scripts/verificar.py` en verde, incluida la puerta de contratos C8, que hoy falla solo por la ausencia del plugin.
- Primera ronda con material de CO, EC y PE y una entidad de control: todos los defectos sembrados encontrados y ninguno inventado en la entidad de control (fuente: `tests/ronda_familia.py calificar`).
- Línea base de costo por comando fijada en `families/criterio-chro/eficiencia.json`.

**Aprobada por José:** 15-dic-2026 (piloto); diseño aprobado el 14-dic-2026.
