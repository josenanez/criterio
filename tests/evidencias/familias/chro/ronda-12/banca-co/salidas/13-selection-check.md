# /criterio-talent:selection-check 

El reporte señala tres puntos para atender: un título sin hallar en el registro público, una pregunta de la guía que toca un dato protegido y una vacante con menos canales de los que pide la política. Cada proceso se compara contra sus propias reglas; no hay puntaje ni orden entre candidatos.

# La evaluación, igual para todos · Banco Cordillera Sintético · periodo 2026-11

**Entidad:** Banco Cordillera Sintético (901555123) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Cándido, versión 1.7.0 · **Comando:** `selection-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un título o una tarjeta profesional no aparece, o está vencida, en el registro público (`credential_not_found`) | CAN-101: «Contador público» en Registro público de títulos: no encontrado | — | — | — | `60-evaluacion/verificaciones.csv` fila 2 |
| 2 | Una pregunta de la guía o de una entrevista toca un dato protegido por la ley o prohibido por la política (`interview_protected_question`) | VAC-04: la guía pregunta por La religión o las convicciones («¿Qué religión practica?»); Ley 1581 de 2012, art. 5 (F-10) | — | — | — | `60-evaluacion/guia-entrevista.csv` fila 8 |
| 3 | Una vacante se publicó en menos canales de los que pide la política (`vacancy_single_channel`) | VAC-01: se publicó en 1 canal y la política pide 2 | — | — | — | `60-evaluacion/publicaciones.csv` |

## El resultado

**Guías de entrevista:** 4 · **Entrevistas:** 11 · **Pruebas:** 11 · **Verificaciones:** 10 · **Referencias:** 11 · **Decisiones registradas:** 1

| Vacante | Preguntas en la guía | Entrevistados | Pruebas | Canales | Decisión registrada |
|---|---|---|---|---|---|
| VAC-01 | 3 | 8 | 8 | 1 | no |
| VAC-02 | 2 | 2 | 2 | 2 | no |
| VAC-03 | 1 | 1 | 1 | 2 | sí |
| VAC-04 | 1 | 0 | 0 | 2 | no |

Sin puntaje y sin orden: cada proceso se compara contra sus propias reglas, igual para todos los candidatos. La decisión es de la persona.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `60-evaluacion/guia-entrevista.csv`
- `60-evaluacion/publicaciones.csv`
- `60-evaluacion/verificaciones.csv`

---
Corrida registrada como `2026-11-16-selection-check-1`. Los términos de la versión 1.6 ya estaban vigentes, así que no hizo falta registrar una aceptación nueva.