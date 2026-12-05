---
name: ai-use-register
description: "El registro de usos de inteligencia artificial de la organización: qué sistema, qué datos procesa, si son personales, con qué base legal, con qué evaluación de impacto y quién responde. Úsalo al revisar el gobierno de los usos de IA. AI use register, personal data, impact assessment."
---

# El registro de usos de inteligencia artificial

`50-ia/registro.*`: una fila por uso de IA, con el sistema (el modelo de lenguaje (LLM) de un proveedor, uno interno o un modelo propio), los datos que procesa, si son personales, la base legal de ese tratamiento, la fecha de su evaluación de impacto y el dueño del uso.

| Lo que encuentra | Señal |
|---|---|
| Un uso que procesa datos personales sin base legal registrada | `ai_use_personal_data_without_basis` |
| Un uso que procesa datos personales sin evaluación de impacto | `ai_use_without_impact_assessment` |
| Un uso de IA sin dueño | `ai_use_without_owner` |

Los datos que procesa cada uso los dice el registro de la organización; no se deducen.

## Lo que no se hace

No se decide si un uso es aceptable ni qué base legal le corresponde: eso es del dueño del uso y del oficial de protección de datos.
