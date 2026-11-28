# /criterio-risk-appetite:framework-check 

Términos vigentes (versión 1.6, aceptados en la instalación 1.2.0). El marco tiene cuatro señales: dos límites sin dueño y dos con la revisión vencida. La declaración de apetito no figura en la ficha del periodo.

# El marco y la declaración · Aseguradora de los Andes Sintética · periodo 2026-11

**Entidad:** Aseguradora de los Andes Sintética (96845678-0) · **Fecha de corte:** 2026-11-25 · **Agente:** Severo, versión 1.2.0 · **Comando:** `framework-check`

## Lo que hay que atender

| # | Señal | Qué | Responsable | Días | Cita |
|---|---|---|---|---|---|
| 1 | Límite sin dueño | L-02 · Indicador de cobertura de liquidez | — | — | `00-marco/limites.xlsx` fila 3 |
| 2 | Límite sin dueño | L-22 · Concentración sectorial de la cartera | — | — | `00-marco/limites.xlsx` fila 10 |
| 3 | Revisión vencida | L-32 · Exposición en moneda extranjera: tocaba el 2026-05-31 | Tesorería | 178 | `00-marco/limites.xlsx` fila 11 |
| 4 | Revisión vencida | L-02 · Indicador de cobertura de liquidez: tocaba el 2026-06-30 | — | 148 | `00-marco/limites.xlsx` fila 3 |

## El resultado

**Declaración de apetito:** — · revisada por la junta el — · próxima revisión —.

L-02 y L-22 no tienen dueño. L-32 y L-02 pasaron su fecha de revisión. Los otros 9 límites tienen dueño y revisión vigente. El marco fija quién es el dueño y cuándo se revisa cada límite. Aquí solo se dice cuál falta o se venció.

## Lo que no se pudo procesar

Ningún área reportó la exposición de 2026-11 para los 11 límites (L-01, L-02, L-03, L-04, L-05, L-06, L-07, L-12, L-22, L-32 y L-42). El archivo es `10-exposicion/exposicion_2026-10.xlsx`.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-marco/limites.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cro/FUENTES.es.md)

---

La corrida quedó registrada como `2026-11-25-framework-check-1`. La salida está en `corridas/salida-framework-check.md` y el reporte completo en `apetito/2026-11/reporte-framework-check.md`.

Nota: la tabla anterior resume las columnas del reporte del motor. La lista completa de los 11 límites con dueño y próxima revisión está en el archivo del reporte. En la salida guardada, el texto del reporte va tal cual.