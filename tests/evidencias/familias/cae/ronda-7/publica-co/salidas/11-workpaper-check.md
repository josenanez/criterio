# /criterio-audit-work:workpaper-check 

El reporte de `workpaper-check` del periodo 2026-11 trae cuatro señales abiertas, dos de ellas en el programa de TR-01 y en el de TR-02. Los términos (versión 1.6) estaban vigentes y no hizo falta registrar una aceptación nueva. Corrí todo con `--today 2026-11-24`.

# El programa y los papeles · Instituto Departamental de Fomento Sintético · periodo 2026-11

**Entidad:** Instituto Departamental de Fomento Sintético (899999432) · **Fecha de corte:** 2026-11-24 · **Procesado:** 2026-11-24 · **Agente:** Justo, versión 1.5.0 · **Comando:** `workpaper-check`

## Lo que hay que atender

| # | Señal | Qué | Cita |
|---|---|---|---|
| 1 | Un hallazgo no cita un papel de trabajo, o cita uno que no existe (norma 14.6) | TR-01 · H-02: cita PT-09, que no está en el índice de papeles | `20-trabajos/TR-01_subsidios/PT-02.pdf` |
| 2 | El programa no tiene la aprobación del responsable de auditoría antes de su primer papel (norma 13.6) | TR-02: el programa se aprobó el 2026-03-16, después del primer papel (2026-03-09) | `20-trabajos/TR-02_ciberseguridad/aprobacion-del-programa.pdf` |
| 3 | Un paso del programa no tiene papel ni la razón por la que no aplica (norma 12.3) | TR-01 · paso P4 «Revisar las reservas presupuestales» | `20-trabajos/TR-01_subsidios/programa_de_trabajo.xlsx` fila 5 |
| 4 | Un papel no tiene la revisión del supervisor y la aprobación del responsable de auditoría antes de la fecha del informe (normas 12.3 y 14.6) | TR-01 · PT-03: no tiene la revisión del supervisor | `20-trabajos/TR-01_subsidios/indice_de_papeles.xlsx` fila 4 |

## El resultado

| Trabajo | Programa aprobado | Pasos | Papeles | Pasos sin papel | Papeles sin revisión | Hallazgos | Informe |
|---|---|---|---|---|---|---|---|
| TR-01 | 2026-02-06 | 4 | 3 | P4 | PT-03 | 2 | 2026-04-30 |
| TR-02 | 2026-03-16 | 4 | 3 | — | — | 1 | 2026-05-29 |

## Lo que no se pudo procesar
Todo lo que llegó se procesó.

## Las preguntas que hizo
Ninguna en esta corrida.

## Fuentes
- `20-trabajos/TR-01_subsidios/PT-02.pdf`
- `20-trabajos/TR-01_subsidios/indice_de_papeles.xlsx`
- `20-trabajos/TR-01_subsidios/programa_de_trabajo.xlsx`
- `20-trabajos/TR-02_ciberseguridad/aprobacion-del-programa.pdf`
- Fuentes técnicas: F-01 (families/criterio-cae/FUENTES.es.md)

La corrida quedó registrada como `2026-11-24-workpaper-check-1`. El reporte está en `trabajos/2026-11/reporte-workpaper-check.md` y lo que te mostré, en `corridas/salida-workpaper-check.md`. La decisión sobre cada señal es del auditor.