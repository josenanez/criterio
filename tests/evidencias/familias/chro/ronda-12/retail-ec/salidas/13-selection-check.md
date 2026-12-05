# /criterio-talent:selection-check 

Dos señales abiertas en este periodo, ambas sobre cómo se trató a un mismo candidato. Además, a tres vacantes les falta el perfil procesado por Norma. La decisión sobre las personas es de quien la firma.

# La evaluación, igual para todos · Almacenes del Pacífico Sintéticos · periodo 2026-11

**Entidad:** Almacenes del Pacífico Sintéticos (1792345678001) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Cándido, versión 1.7.0 · **Comando:** `selection-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Se consultó una referencia sin la autorización del candidato (`reference_without_consent`) | CAN-601: se consultó la referencia de Ana Gil sin la autorización del candidato registrada | — | — | — | `60-evaluacion/referencias.csv` fila 2 |
| 2 | A un candidato se le hicieron preguntas que no están en la guía (`interview_off_guide`) | CAN-601: la entrevista de VAC-51 tiene 1 pregunta fuera de la guía | — | — | — | `60-evaluacion/entrevistas.csv` fila 4 |

## El resultado

**Guías de entrevista:** 3 · **Entrevistas:** 9 · **Pruebas:** 10 · **Verificaciones:** 9 · **Referencias:** 10 · **Decisiones registradas:** 1

| Vacante | Preguntas en la guía | Entrevistados | Pruebas | Canales | Decisión registrada |
|---|---|---|---|---|---|
| VAC-51 | 2 | 7 | 7 | 2 | no |
| VAC-52 | 1 | 2 | 2 | 2 | no |
| VAC-53 | 0 | 0 | 1 | 2 | sí |
| VAC-54 | 1 | 0 | 0 | 2 | no |

Sin puntaje y sin orden: cada proceso se compara contra sus propias reglas, igual para todos los candidatos. La decisión es de la persona.

## Lo que no se pudo procesar

- `20-vacantes`: la vacante VAC-51 no tiene un perfil procesado por Norma: sus candidatos no se contrastan requisito por requisito
- `20-vacantes`: la vacante VAC-52 no tiene un perfil procesado por Norma: sus candidatos no se contrastan requisito por requisito
- `20-vacantes`: la vacante VAC-53 no tiene un perfil procesado por Norma: sus candidatos no se contrastan requisito por requisito

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `60-evaluacion/entrevistas.csv`
- `60-evaluacion/referencias.csv`

---
Corrida registrada como `2026-11-16-selection-check-1`. Los términos (v1.6) ya estaban aceptados por José Francisco Ñáñez el 2026-11-16, así que no hubo que registrarlos de nuevo.