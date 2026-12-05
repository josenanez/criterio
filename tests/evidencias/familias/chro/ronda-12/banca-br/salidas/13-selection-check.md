# /criterio-talent:selection-check 

Evaluación del periodo 2026-11 con dos señales abiertas: pruebas distintas en VAC-01 y VAC-03 cerrada sin registro de decisión. Sin puntaje ni orden.

# La evaluación, igual para todos · Banco Bandeirante Sintético · periodo 2026-11

**Entidad:** Banco Bandeirante Sintético (23456789000155) · **Fecha de corte:** 2026-11-16 · **Agente:** Cándido, versión 1.7.0 · **Comando:** `selection-check`

## Lo que hay que atender

| # | Señal | Qué | Cita |
|---|---|---|---|
| 1 | Los candidatos de una vacante no presentaron la misma prueba con el mismo umbral (`assessment_inconsistent`) | VAC-01: no presentaron la misma prueba con el mismo umbral (2 pruebas, 1 umbral) | `60-evaluacion/pruebas.csv` filas 2 a 9 |
| 2 | Una vacante se cerró sin registro de quién decidió ni con qué evidencia (`decision_without_record`) | VAC-03: se cerró el 2026-03-10 y no hay registro de quién decidió ni con qué evidencia | `60-evaluacion/decisiones.csv` |

## El resultado

**Guías de entrevista:** 5 · **Entrevistas:** 11 · **Pruebas:** 11 · **Verificaciones:** 10 · **Referencias:** 11 · **Decisiones registradas:** 1

| Vacante | Preguntas en la guía | Entrevistados | Pruebas | Canales | Decisión registrada |
|---|---|---|---|---|---|
| VAC-01 | 3 | 8 | 8 | 2 | no |
| VAC-02 | 2 | 2 | 2 | 2 | no |
| VAC-03 | 1 | 1 | 1 | 2 | no |
| VAC-04 | 3 | 0 | 0 | 2 | no |
| VAC-05 | 1 | 0 | 0 | 2 | sí |

Sin puntaje y sin orden: cada proceso se compara contra sus propias reglas, igual para todos los candidatos. La decisión es de la persona.

**Lo que no se pudo procesar:** todo lo que llegó se procesó. **Preguntas que hizo:** ninguna en esta corrida.

**Fuentes:** `60-evaluacion/decisiones.csv`, `60-evaluacion/pruebas.csv`

---

Los términos estaban vigentes (versión 1.6, aceptada con la versión 1.7.0 instalada), así que no hizo falta registrar la aceptación otra vez. La corrida quedó registrada como `2026-11-16-selection-check-1`, con 6 hallazgos según el motor. La salida está en `estado-talento/23456789000155-banco-bandeirante-sintetico/corridas/salida-selection-check.md`. El reporte completo está en `seleccion/2026-11/reporte-selection-check.md`, en la misma carpeta de estado.