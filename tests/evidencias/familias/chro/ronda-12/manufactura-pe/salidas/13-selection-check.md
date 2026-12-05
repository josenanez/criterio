# /criterio-talent:selection-check 

# La evaluación, igual para todos · Ensambladora del Callao Sintética · periodo 2026-11

Los términos 1.6 ya estaban vigentes y aceptados, así que no hizo falta registrar una aceptación nueva. El reporte señala dos cosas por atender y tres vacantes que no se pudieron contrastar contra su perfil.

**Entidad:** Ensambladora del Callao Sintética (20608765432) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Cándido, versión 1.7.0 · **Comando:** `selection-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una vacante se cerró sin registro de quién decidió ni con qué evidencia (`decision_without_record`) | VAC-83: se cerró el 2026-04-10 y no hay registro de quién decidió ni con qué evidencia | — | — | — | `60-evaluacion/decisiones.csv` |
| 2 | La entrevista de un candidato no registra evidencia para un requisito esencial (`interview_requirement_missing`) | CAN-801: la entrevista de VAC-81 no registra evidencia para el requisito R1 | — | — | — | `60-evaluacion/entrevistas.csv` fila 2 |

## El resultado

**Guías de entrevista:** 3 · **Entrevistas:** 9 · **Pruebas:** 10 · **Verificaciones:** 9 · **Referencias:** 10 · **Decisiones registradas:** 0

| Vacante | Preguntas en la guía | Entrevistados | Pruebas | Canales | Decisión registrada |
|---|---|---|---|---|---|
| VAC-81 | 2 | 7 | 7 | 2 | no |
| VAC-82 | 1 | 2 | 2 | 2 | no |
| VAC-83 | 0 | 0 | 1 | 2 | no |
| VAC-84 | 1 | 0 | 0 | 2 | no |

Sin puntaje y sin orden: cada proceso se compara contra sus propias reglas, igual para todos los candidatos. La decisión es de la persona.

## Lo que no se pudo procesar

- `20-vacantes`: la vacante VAC-81 no tiene un perfil procesado por Norma: sus candidatos no se contrastan requisito por requisito
- `20-vacantes`: la vacante VAC-82 no tiene un perfil procesado por Norma: sus candidatos no se contrastan requisito por requisito
- `20-vacantes`: la vacante VAC-83 no tiene un perfil procesado por Norma: sus candidatos no se contrastan requisito por requisito

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `60-evaluacion/decisiones.csv`
- `60-evaluacion/entrevistas.csv`

---
La salida quedó en `estado-talento/20608765432-ensambladora-del-callao-sintetica/corridas/salida-selection-check.md`. La corrida quedó registrada como `2026-11-16-selection-check-1`, con 13 hallazgos.