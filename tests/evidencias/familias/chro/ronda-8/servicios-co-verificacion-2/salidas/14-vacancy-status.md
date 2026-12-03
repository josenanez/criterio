# /criterio-talent:vacancy-status 

Dos vacantes siguen abiertas después de su plazo de cobertura: VAC-A1 y VAC-A4. Los términos vigentes (versión 1.6) ya estaban aceptados en la configuración, así que no hizo falta registrar una aceptación nueva.

# Las vacantes contra su plazo · Consultores Asociados del Café Sintéticos · periodo 2026-11

**Entidad:** Consultores Asociados del Café Sintéticos (901777654) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Cándido, versión 1.5.1 · **Comando:** `vacancy-status`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una vacante sigue abierta después del plazo de cobertura de la política (`vacancy_past_target`) | VAC-A1 · PV-01: abierta desde el 2026-08-01; la política da 45 días y el plazo venció el 2026-09-15 | — | Daniela Cárdenas | 62 | `20-vacantes/registro-vacantes.xlsx` fila 2 |
| 2 | Una vacante sigue abierta después del plazo de cobertura de la política (`vacancy_past_target`) | VAC-A4 · PV-07: abierta desde el 2026-07-01; la política da 90 días y el plazo venció el 2026-09-29 | — | Felipe Arango | 48 | `20-vacantes/registro-vacantes.xlsx` fila 5 |

## El resultado

| Vacante | Perfil | Apertura | Plazo | Tope | Cierre | Días | Responsable |
|---|---|---|---|---|---|---|---|
| VAC-A1 | PV-01 | 2026-08-01 | 45 días | 2026-09-15 | — | 107 | Daniela Cárdenas |
| VAC-A2 | PV-04 | 2026-10-25 | 45 días | 2026-12-09 | — | 22 | Daniela Cárdenas |
| VAC-A3 | PV-03 | 2026-02-01 | 45 días | 2026-03-18 | 2026-03-10 | 37 | Felipe Arango |
| VAC-A4 | PV-07 | 2026-07-01 | 90 días | 2026-09-29 | — | 138 | Felipe Arango |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `20-vacantes/registro-vacantes.xlsx`

La corrida quedó registrada como `2026-12-03-vacancy-status-1`. La salida está en `estado-talento/901777654-consultores-asociados-del-cafe-sinteticos/corridas/salida-vacancy-status.md`.

La fecha de registro de la corrida salió como 2026-12-03, no 2026-11-16, porque `corrida` no acepta `--today`. El reporte sí usa el corte 2026-11-16.