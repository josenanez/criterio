En PRD-NOMINA no hay cadena de intención que revisar: no existe ningún `intent.md`, `spec.md` ni `plan.md`, y ninguna ficha de requerimiento tiene `artifacts`. No registré rutas ni fechas, porque lo que no existe no se escribe. La corrida quedó registrada como `2026-11-20-intent-check-1`.

- **Términos:** ya estaban vigentes (aceptados el 2026-11-20 a nombre de José Francisco Ñáñez), así que no hubo que registrar nada.
- **Señales de la cadena:** `spec_without_intent`, `intent_changed_after_spec` y `build_without_plan` dan 0 las tres. Con cero artefactos no hay orden que comparar, así que eso no significa que la cadena esté completa.
- **Otras señales del mismo cálculo (no son de esta cadena):**
  - REQ-001 y REQ-002 están aceptados sin criterio de aceptación.
  - Los proyectos PRY-201 y PRY-202 a los que apuntan no tienen ficha, así que no se pudo confirmar el vínculo.
  - REQ-003 no tiene hallazgos.
- **Quién la completa:** el comité aprobó construir REQ-001 y REQ-002 el 2026-10-15, con Julián Estrada y Paula Mejía como dolientes. Escribir la intención, la especificación y el plan les toca a ellos; este comando no los redacta ni juzga su contenido.

La salida completa está en `estado-producto/PRD-NOMINA/corridas/salida-intent-check.md`.