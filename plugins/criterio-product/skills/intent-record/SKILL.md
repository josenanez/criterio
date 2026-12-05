---
name: intent-record
description: "Cómo se lleva a la ficha de cada requerimiento la cadena de artefactos del AI-Native SDLC Playbook —intent.md, spec.md y plan.md— con su ruta y su fecha, y qué señala: la especificación sin intención, la intención que cambió después de su especificación y lo que se construye sin plan. Úsalo al procesar un intent.md, un spec.md o un plan.md. Intent, spec, plan, AI-native SDLC."
---

# La cadena de intención, especificación y plan

En la ficha del requerimiento, `artifacts` lleva un objeto por cada archivo que existe, con `source` (la ruta en el repositorio) y `date` (la fecha del último cambio, del commit o del documento):

| Clave | El archivo | Qué es |
|---|---|---|
| `intent` | `intent.md` | La idea en palabras de quien la tuvo: problema, resultado esperado, restricciones y preguntas abiertas |
| `spec` | `spec.md` | Requisitos y diseño, con las áreas de preocupación |
| `plan` | `plan.md` | Los archivos que cambian, el orden y las pruebas |

Cada requerimiento tiene los suyos en `intent/`, en una carpeta con su código (`intent/REQ-001/intent.md`) o con su código al frente del nombre (`intent/REQ-001-intent.md`); el documento dice a qué requerimiento pertenece. Un archivo que no existe no se escribe: su ausencia es lo que el motor compara.

| Lo que encuentra | Señal |
|---|---|
| Una especificación sin su intención | `spec_without_intent` |
| Una intención que cambió después de su especificación | `intent_changed_after_spec` |
| Un requerimiento aceptado o en construcción, con su proyecto, sin plan | `build_without_plan` |

Fuente del modelo: Anthropic, *The AI-Native SDLC Playbook*.

## Lo que no se hace

No se redacta ni se corrige un intent, una especificación o un plan: se muestra la cadena y la persona la completa.
