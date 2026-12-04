---
name: model-inventory
description: "El inventario de modelos, incluidos los de IA: cada modelo en producción con su dueño, su validación dentro del plazo que fija la política según su riesgo, y una validación independiente de quien lo desarrolló. Úsalo al revisar el inventario de modelos o la validación de un modelo de crédito, fraude o IA generativa. Model risk, model inventory, AI models, independent validation."
---

# El inventario de modelos

`50-modelos/inventario.*`: una fila por modelo, con modelo, tipo (crédito, fraude, IA generativa…), uso, dueno, desarrollador, riesgo (alto, medio, bajo, como lo clasifica la organización), en_produccion, ultima_validacion y validador.

Cada cuántos meses se valida un modelo según su riesgo lo fija la organización en `models.validation_months` de la configuración, por ejemplo `{"alto": 12, "medio": 24, "bajo": 36}`.

| Lo que encuentra | Señal |
|---|---|
| Un modelo en producción sin validar, o con la última validación más vieja que el plazo de su riesgo | `model_validation_overdue` |
| Un modelo en producción sin dueño | `model_without_owner` |
| Un modelo validado por quien lo desarrolló | `model_validation_not_independent` |

Los modelos que no están en producción se listan y no se revisan.

## Lo que no se hace

No se clasifica el riesgo de un modelo ni se juzga su desempeño: el código compara fechas y nombres contra lo que la organización registró, y la persona decide.
