# /criterio-audit-work:workpaper-check 

Los términos están vigentes (versión 1.6, aceptados en 1.3.0), así que no hizo falta registrar una aceptación nueva. Dejo el reporte tal cual lo escribió el motor:

# El programa y los papeles · Manufacturas del Pacífico Sintéticas · periodo 2026-11

**Entidad:** Manufacturas del Pacífico Sintéticas (MPB160512QR8) · **Fecha de corte:** 2026-11-24 · **Agente:** Justo, versión 1.3.0 · **Comando:** `workpaper-check`

## Lo que hay que atender

| # | Señal | Qué | Cita |
|---|---|---|---|
| 1 | Un hallazgo no cita un papel que exista (norma 14.6) | TR-01 · H-02: cita PT-09, que no está en el índice de papeles | `20-trabajos/TR-01_inventarios-de-planta/PT-02.pdf` |
| 2 | Programa sin aprobación antes de su primer papel (norma 13.6) | TR-02: el programa se aprobó el 2026-03-16, después del primer papel (2026-03-09) | `20-trabajos/TR-02_ciberseguridad/aprobacion-del-programa.pdf` |
| 3 | Paso sin papel ni razón por la que no aplica (norma 12.3) | TR-01 · paso P4 «Revisar las mermas» | `20-trabajos/TR-01_inventarios-de-planta/programa_de_trabajo.xlsx` fila 5 |
| 4 | Papel sin revisión del supervisor ni aprobación del responsable de auditoría antes del informe (normas 12.3 y 14.6) | TR-01 · PT-03: no tiene la revisión del supervisor | `20-trabajos/TR-01_inventarios-de-planta/indice_de_papeles.xlsx` fila 4 |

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

- `20-trabajos/TR-01_inventarios-de-planta/PT-02.pdf`
- `20-trabajos/TR-01_inventarios-de-planta/indice_de_papeles.xlsx`
- `20-trabajos/TR-01_inventarios-de-planta/programa_de_trabajo.xlsx`
- `20-trabajos/TR-02_ciberseguridad/aprobacion-del-programa.pdf`
- Fuentes técnicas: F-01 (families/criterio-cae/FUENTES.es.md)

La corrida quedó registrada como `2026-11-24-workpaper-check-1`. La salida está en `estado-auditoria/MPB160512QR8-manufacturas-del-pacifico-sinteticas/corridas/salida-workpaper-check.md`.

Hice dos cosas fuera de lo indicado:
- La sesión corrió en `<espacio>`, y el primer comando que ejecuté usó `cd` y `mkdir`. Creé una carpeta `corridas` vacía dentro de `.criterio` y la borré enseguida.
- En la salida guardada puse una línea antes del reporte sobre el estado de los términos.

La decisión sobre estas señales es del auditor.