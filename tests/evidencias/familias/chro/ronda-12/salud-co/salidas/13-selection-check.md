# /criterio-talent:selection-check 

Corrí `selection-check` para el periodo 2026-11 con la configuración de la entidad 900888321, con corte al 2026-11-16. Los términos estaban vigentes (versión 1.6) y no hizo falta registrar una aceptación nueva. El reporte lo escribió el motor y lo copio tal cual:

# La evaluación, igual para todos · Clínica Altos del Valle Sintética · periodo 2026-11

**Entidad:** Clínica Altos del Valle Sintética (900888321) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Cándido, versión 1.7.0 · **Comando:** `selection-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un finalista llegó a la oferta sin ningún título verificado (`credential_not_verified`) | CAN-901: llegó a Finalista sin ningún título verificado en un registro público | — | — | — | `50-ats/exportacion-ats.csv` fila 2 |
| 2 | Una referencia contradice la hoja de vida (`reference_contradicts_cv`) | CAN-901: la referencia de Ana Gil contradice la hoja de vida | — | — | — | `60-evaluacion/referencias.csv` fila 2 |

## El resultado

**Guías de entrevista:** 3 · **Entrevistas:** 11 · **Pruebas:** 11 · **Verificaciones:** 9 · **Referencias:** 11 · **Decisiones registradas:** 1

| Vacante | Preguntas en la guía | Entrevistados | Pruebas | Canales | Decisión registrada |
|---|---|---|---|---|---|
| VAC-91 | 3 | 8 | 8 | 2 | no |
| VAC-92 | 2 | 2 | 2 | 2 | no |
| VAC-93 | 1 | 1 | 1 | 2 | sí |

Sin puntaje y sin orden: cada proceso se compara contra sus propias reglas, igual para todos los candidatos. La decisión es de la persona.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `50-ats/exportacion-ats.csv`
- `60-evaluacion/referencias.csv`

La salida quedó guardada en `estado-talento/900888321-clinica-altos-del-valle-sintetica/corridas/salida-selection-check.md`. La corrida quedó registrada como `2026-11-16-selection-check-1`, con 4 hallazgos.

El motor no pidió ninguna respuesta en esta corrida.