---
name: churn-record
description: "Los clientes perdidos con su motivo, cruzados con el embudo: un cliente perdido que sigue con oportunidades abiertas infla el pronóstico. Úsalo al revisar la pérdida de clientes. Churn, lost accounts, pipeline."
---

# Los clientes perdidos

`70-clientes/clientes-perdidos.*`: una fila por cliente perdido, con su cuenta del CRM, su nombre, la fecha en que se perdió y el motivo registrado. El embudo es la última exportación del CRM de `10-crm/`.

| Lo que encuentra | Señal |
|---|---|
| Un cliente perdido que sigue con una oportunidad abierta en el embudo | `churned_account_in_pipeline` |
| Un cliente perdido sin motivo registrado | `churn_without_reason` |

## Lo que no se hace

No se escribe el motivo de una pérdida ni se cierra una oportunidad: eso es del responsable de la cuenta.
