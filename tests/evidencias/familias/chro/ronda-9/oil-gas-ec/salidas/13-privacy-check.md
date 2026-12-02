# /criterio-talent:privacy-check 

Los términos (versión 1.6) están vigentes y ya estaban aceptados, así que no hizo falta registrar una aceptación nueva. El reporte señala seis casos que atender, de tres tipos. Lo copio tal cual, como lo escribió el motor.

# La autorización y la conservación de los datos · Operadora Petrolera del Oriente (sintética) · periodo 2026-11

**Entidad:** Operadora Petrolera del Oriente (sintética) (1792876543001) · **Fecha de corte:** 2026-11-16 · **Agente:** Cándido 1.4.0

## Lo que hay que atender

| # | Señal | Qué | Días | Cita |
|---|---|---|---|---|
| 1 | Pasó la conservación (`retention_exceeded`) | CAN-B09: su proceso terminó el 2026-06-09. La política conserva los datos 120 días, hasta el 2026-10-07, y siguen en la carpeta. | 40 | `50-ats/exportacion-ats.csv` fila 10 · `30-candidatos/VAC-B3/CAN-B09/hoja-de-vida.pdf` |
| 2 | Sin autorización (`consent_missing`) | CAN-B04: no está en el registro de autorizaciones. | — | `30-candidatos/VAC-B1/CAN-B04/hoja-de-vida.pdf` |
| 3 | Autorización posterior (`consent_missing`) | CAN-B07: la autorización es del 2026-09-17, después de recibir sus datos el 2026-09-05. | — | `40-autorizaciones/registro-autorizaciones.csv` fila 7 · `30-candidatos/VAC-B2/CAN-B07/hoja-de-vida.pdf` |
| 4 | Dato que no se debe tratar (`protected_data_received`) | CAN-B02: llegó fotografía. Se excluye del análisis. | — | `30-candidatos/VAC-B1/CAN-B02/foto.jpg` · `.../hoja-de-vida.pdf` |
| 5 | Dato que no se debe tratar | CAN-B06: llegó fecha de nacimiento. Se excluye. | — | `30-candidatos/VAC-B1/CAN-B06/hoja-de-vida.pdf` |
| 6 | Dato que no se debe tratar | CAN-B06: llegó fotografía. Se excluye. | — | `30-candidatos/VAC-B1/CAN-B06/foto.jpg` · `.../hoja-de-vida.pdf` |

## El resultado

**Conservación de la política:** 120 días.

| Candidato | Recibido | Autorización | Estado | Conservar hasta | Excluido |
|---|---|---|---|---|---|
| CAN-B01 | 2026-09-05 | 2026-09-05 | Entrevista | — | — |
| CAN-B02 | 2026-09-05 | 2026-09-05 | Entrevista | — | fotografía |
| CAN-B03 | 2026-09-05 | 2026-09-05 | Entrevista | — | — |
| CAN-B04 | 2026-09-05 | — | Entrevista | — | — |
| CAN-B05 | 2026-09-05 | 2026-09-05 | Entrevista | — | — |
| CAN-B06 | 2026-09-05 | 2026-09-05 | Entrevista | — | fecha de nacimiento, fotografía |
| CAN-B07 | 2026-09-05 | 2026-09-17 | Entrevista | — | — |
| CAN-B08 | 2026-09-05 | 2026-09-05 | Entrevista | — | — |
| CAN-B09 | 2026-03-01 | 2026-03-01 | No seleccionado | 2026-10-07 | — |
| CAN-B10 | 2026-09-05 | 2026-09-05 | Entrevista | — | — |

Lo excluido no se copia ni se usa. El reporte solo dice que llegó.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

Los nueve archivos citados en la tabla: las hojas de vida y fotos de CAN-B02, B04, B06, B07 y B09, `40-autorizaciones/registro-autorizaciones.csv` y `50-ats/exportacion-ats.csv`.

No borré ni moví datos de nadie. La supresión de los datos de CAN-B09 la hace una persona.

La salida quedó en `estado-talento/1792876543001-operadora-petrolera-del-oriente-sintetica/corridas/salida-privacy-check.md`. La corrida quedó registrada como `2026-11-16-privacy-check-1`, con 13 hallazgos.