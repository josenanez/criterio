La corrida de `/intent-check` sobre PRD-QR (Pagos QR) terminó y quedó registrada como `2026-11-20-intent-check-1`. El texto completo está en `estado-producto/PRD-QR/corridas/salida-intent-check.md`.

Los términos ya estaban vigentes (versión 1.6, aceptados el 2026-11-20 a nombre de José Francisco Ñáñez), así que no hubo que pedirlos de nuevo. Pasé `--today 2026-11-20` en las llamadas que lo aceptan. `corrida-inicio` y `terminos` no tienen esa opción.

De los 4 requerimientos, solo REQ-001 tiene archivos de la cadena:
- **`intent_changed_after_spec` (REQ-001):** la intención es del 2026-09-12 y la especificación del 2026-09-10. La intención cambió 2 días después de especificarse. Su encabezado dice «revisada después de las entrevistas».
- **`build_without_plan` (REQ-001):** está aceptado desde el 2026-10-08 y asignado a PRY-101, pero no tiene `plan.md`.
- **`spec_without_intent`:** no apareció en ningún requerimiento.
- **REQ-002, REQ-003 y REQ-004:** no tienen ningún archivo de la cadena. El motor no los marcó por ello. REQ-003 está aceptado y asignado a PRY-105, pero tampoco salió como `build_without_plan`, y no deduje por qué.

La carpeta de fichas de proyecto no existe, así que el motor no pudo confirmar PRY-101 ni PRY-105 (`trace_not_confirmed`). No son señales de esta cadena, pero aparecieron en la misma corrida.

La corrida contó 16 hallazgos en 16 segundos. No juzgué si la intención o la especificación son buenas, ni redacté el plan.