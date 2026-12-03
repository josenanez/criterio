---
name: governance-record
description: "Cómo se registra en la ficha del periodo de Custodia cada política con su fecha de aprobación y de revisión, cada plazo de conservación por tipo de dato y cada término de los informes de dirección, con la cita. Úsalo al procesar `00-referencia/` y `20-informes/`. Governance record, policies, retention, glossary terms."
---

# La ficha del periodo de Custodia

Una ficha por periodo, en `<estado>/gobierno/<AAAA-MM>/ficha.json`. El catálogo, el registro de bases y el glosario no se copian aquí: los procesa el motor. Aquí va lo que solo traen los documentos.

```json
{
  "policies": [{"name": "Política de datos", "approved": "2023-06-01", "next_review": "2025-06-01",
                "source": "00-referencia/politica_de_datos.pdf, p. 1"}],
  "retention": [{"type": "Clientes", "months": 120, "source": "00-referencia/politica_de_conservacion.pdf, p. 3"},
                {"type": "Leads", "months": 6, "datasets": ["DS-MKT-04"], "source": "00-referencia/politica_de_conservacion.pdf, p. 4"}],
  "report_terms": [{"term": "Cartera vencida", "source": "20-informes/informe_junta_2026-10.pdf, p. 2"},
                   {"term": "Cartera de crédito total", "glossary_term": "Cartera de crédito", "source": "20-informes/informe_junta_2026-10.pdf, p. 2"}],
  "reviewed": [],
  "questions": []
}
```

## Cómo se decide cada uno

- **`policies`**: cada política con el nombre que le da su documento, su fecha de aprobación y la fecha en que debe revisarse, tal como constan. Si el documento no dice la fecha de revisión, va vacía y se pregunta.
- **`retention`**: cada tipo de dato con el plazo de conservación que fija la política, en meses, y el tipo escrito como lo nombra el catálogo. **`months` solo cuando el plazo corre desde que el dato se registró o desde la última interacción**; si corre desde un evento que la exportación no trae —el fin del contrato, el cierre de la vacante—, `months` va vacío. Si el catálogo no trae el tipo de dato, `datasets` lista los conjuntos que cubre ese plazo, cada uno porque el registro de operaciones de tratamiento o el catálogo los asocia a ese tipo, no por su nombre.
- **`catalog_review_months`** y **`processing_review_months`**, con su `catalog_review_source` y `processing_review_source`: cada cuántos meses la política pide revisar el registro de cada conjunto en el catálogo y el registro de las operaciones de tratamiento. Si la política no lo dice, van vacíos.
- **`retention`** también puede venir de la tabla de conservación de `00-referencia/` (o `00-marco/`): esa la procesa el motor, y aquí no se copia.
- **`report_terms`**: cada indicador o término que un informe de dirección usa para presentar una cifra, en las palabras del informe, una vez por término. Si el glosario define el mismo concepto con otras palabras —«Carteira de Crédito Ativa Total» y «Carteira de Crédito Ativa»—, `glossary_term` lleva el término del glosario tal como está escrito; si no es el mismo concepto, no se pone.
- **`reviewed`**: los documentos de `00-referencia/` y `20-informes/` que se procesaron y no traen nada para la ficha. Un documento citado en otro campo no va aquí, ni las tablas que procesa el motor: el catálogo, el registro de bases y el glosario.

## Lo que nunca va

- Un dato personal, ni siquiera de ejemplo.
- Una fecha o un plazo que el documento no dice, completado para que la ficha se vea entera.
