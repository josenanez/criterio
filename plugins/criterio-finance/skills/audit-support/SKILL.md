---
name: audit-support
description: "The auditor's pack: the request index, how each answer is named, when a request is answered with support and what is done with the ones that arrived in Word, PDF or email. Use it when preparing the pack for the audit or reviewing which requests are still open. Audit requests, PBC list, audit package. Requerimientos del auditor."
---

# The auditor's pack

## The index

The auditor usually delivers their requests as a table —the list of what the client prepares—: it goes in `<YYYY-MM>/50-auditoria/requerimientos/`, in `.xlsx` or `.csv`, with `id` and `solicitud`, and if it brings them, `fecha`, `fecha_limite`, `responsable` and `estado`. A request that arrived in Word, PDF or email is extracted to `audit_requests` in the record applying the close record skill.

## The answers

Each answer is a file in `50-auditoria/respuestas/` whose name starts with the request id: `R-07-partidas-conciliatorias.xlsx`. That way the index cites where it is, without moving or copying anything.

| Status | When |
|---|---|
| Answered with support | There is an answer file with its id |
| Answered without support | The table says answered and there is no file |
| Overdue | Its due date passed without an answer |
| Unanswered | Still within the term |

`audit_request_unanswered` is raised with the ones answered without support and with the overdue ones.
