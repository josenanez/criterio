# /criterio-data-governance:retention-check 

Los términos vigentes (versión 1.6) ya estaban aceptados, así que no hizo falta registrar la aceptación. El reporte sale con fecha de corte 2026-10-15.

# Las políticas y los plazos · Banco do Brasil Sul (sintetizado) · periodo 2026-10

**Entidad:** Banco do Brasil Sul (sintetizado) (00000000000272) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Custodia, versión 1.6.0 · **Comando:** `retention-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un conjunto conserva registros más tiempo del que fija la política para su tipo (`retention_exceeded`) | DS-017 · Logs Autenticação App: conserva registros desde el 2024-05-01, y la política fija 12 meses para «Logs de acesso digital»: todo lo anterior al 2025-10-15 pasó su plazo | — | Segurança Cibernética | 532 | `10-catalogo/catalogo_2026-09-30.xlsx` fila 5 · `00-marco/conservacao_2026-09-30.xlsx` fila 4 |

## El resultado

| Política | Aprobada | Revisión | Documento |
|---|---|---|---|

| Conjunto | Tipo | Plazo | Registro más antiguo | Lo que vence antes del |
|---|---|---|---|---|
| DS-015 | Histórico de transações | 60 meses | 2023-01-10 | 2021-10-15 |
| DS-017 | Logs de acesso digital | 12 meses | 2024-05-01 | 2025-10-15 |

| Operación de tratamiento | Conjunto | Plazo de conservación |
|---|---|---|
| OP-07 ·  | DS-014 | 5 |
| OP-08 ·  | DS-016 | 5 |
| OP-09 ·  | DS-015 | 5 |

Qué se borra o se archiva lo decide el dueño del dato con la política: aquí se dice qué pasó su plazo.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-marco/conservacao_2026-09-30.xlsx`
- `10-catalogo/catalogo_2026-09-30.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cdo/FUENTES.es.md)

---
La corrida quedó registrada como `2026-10-15-retention-check-1`. La salida está en `estado-datos/00000000000272-banco-do-brasil-sul-sintetizado/corridas/salida-retention-check.md`.