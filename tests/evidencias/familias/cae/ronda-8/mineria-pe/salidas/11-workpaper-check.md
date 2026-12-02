# /criterio-audit-work:workpaper-check 

Los términos 1.6 ya estaban vigentes, así que no registré ninguna aceptación nueva. Corrí el reporte con `--today 2026-11-24` y registré la corrida.

# El programa y los papeles · Minera de los Andes Centrales Sintética · periodo 2026-11

**Fecha de corte:** 2026-11-24 · **Agente:** Justo 1.5.0 · **Comando:** `workpaper-check`

## Lo que hay que atender

| # | Señal | Qué | Cita |
|---|---|---|---|
| 1 | Hallazgo sin papel de trabajo en el índice (norma 14.6) | TR-01 · H-02 cita PT-09, que no está en el índice | `20-trabajos/TR-01_inventarios-de-la-mina/PT-02.pdf` |
| 2 | Programa sin aprobación antes del primer papel (norma 13.6) | TR-02: el programa se aprobó el 2026-03-16, después del primer papel (2026-03-09) | `20-trabajos/TR-02_ciberseguridad/aprobacion-del-programa.pdf` |
| 3 | Paso sin papel ni razón de no aplicar (norma 12.3) | TR-01 · paso P4 «Revisar las mermas» | `20-trabajos/TR-01_inventarios-de-la-mina/programa_de_trabajo.xlsx`, fila 5 |
| 4 | Papel sin revisión del supervisor ni aprobación del responsable de auditoría antes del informe (normas 12.3 y 14.6) | TR-01 · PT-03 no tiene la revisión del supervisor | `20-trabajos/TR-01_inventarios-de-la-mina/indice_de_papeles.xlsx`, fila 4 |

## El resultado

| Trabajo | Programa aprobado | Pasos | Papeles | Pasos sin papel | Papeles sin revisión | Hallazgos | Informe |
|---|---|---|---|---|---|---|---|
| TR-01 | 2026-02-06 | 4 | 3 | P4 | PT-03 | 2 | 2026-04-30 |
| TR-02 | 2026-03-16 | 4 | 3 | — | — | 1 | 2026-05-29 |

**Lo que no se pudo procesar:** nada, todo lo que llegó se procesó.
**Preguntas que hizo:** ninguna en esta corrida.

**Fuentes:** los cuatro documentos citados arriba y F-01 (`families/criterio-cae/FUENTES.es.md`).

La decisión sobre cada señal es del auditor.

El reporte completo está en `estado-auditoria/20608812345-minera-de-los-andes-centrales-sintetica/trabajos/2026-11/reporte-workpaper-check.md`. La salida que te mostré quedó en `…/corridas/salida-workpaper-check.md`, y la corrida quedó registrada con el id `2026-11-24-workpaper-check-1`.