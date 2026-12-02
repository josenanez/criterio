# /criterio-talent:privacy-check 

Los términos vigentes (versión 1.6) ya estaban aceptados, así que no hizo falta registrar nada. No borré ni moví ningún dato.

# La autorización y la conservación de los datos · Consultores Asociados del Café Sintéticos · periodo 2026-11

**Entidad:** Consultores Asociados del Café Sintéticos (901777654) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Cándido, versión 1.4.0 · **Comando:** `privacy-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Los datos de un candidato pasaron el tiempo de conservación de la política y siguen en la carpeta (`retention_exceeded`) | CAN-A09: su proceso terminó el 2026-04-10; la política conserva los datos 180 días, hasta el 2026-10-07, y siguen en la carpeta | — | — | 40 | `50-ats/exportacion-ats.csv` fila 10 · `30-candidatos/VAC-A3/CAN-A09/hoja-de-vida.pdf` |
| 2 | No hay autorización de tratamiento de datos del candidato, o es posterior a recibir sus datos (`consent_missing`) | CAN-A04: no está en el registro de autorizaciones de tratamiento de datos | — | — | — | `30-candidatos/VAC-A1/CAN-A04/hoja-de-vida.pdf` |
| 3 | No hay autorización de tratamiento de datos del candidato, o es posterior a recibir sus datos (`consent_missing`) | CAN-A07: la autorización es del 2026-09-17, después de recibir sus datos el 2026-09-05 | — | — | — | `40-autorizaciones/registro-autorizaciones.csv` fila 7 · `30-candidatos/VAC-A2/CAN-A07/hoja-de-vida.pdf` |
| 4 | Llegó un dato que no se debe tratar —fotografía, edad, documento de identidad, salud—, y se excluye del análisis (`protected_data_received`) | CAN-A02: llegó fotografia; se excluye del análisis y no se usa para nada | — | — | — | `30-candidatos/VAC-A1/CAN-A02/foto.jpg` · `30-candidatos/VAC-A1/CAN-A02/hoja-de-vida.pdf` |
| 5 | (igual que la 4) | CAN-A06: llegó fecha de nacimiento; se excluye del análisis y no se usa para nada | — | — | — | `30-candidatos/VAC-A1/CAN-A06/hoja-de-vida.pdf` |
| 6 | (igual que la 4) | CAN-A06: llegó fotografia; se excluye del análisis y no se usa para nada | — | — | — | `30-candidatos/VAC-A1/CAN-A06/foto.jpg` · `30-candidatos/VAC-A1/CAN-A06/hoja-de-vida.pdf` |

## El resultado

**Conservación de la política:** 180 días.

| Candidato | Recibido | Autorización | Estado | Conservar hasta | Excluido |
|---|---|---|---|---|---|
| CAN-A01 | 2026-09-05 | 2026-09-05 | Entrevista | — | — |
| CAN-A02 | 2026-09-05 | 2026-09-05 | Entrevista | — | fotografia |
| CAN-A03 | 2026-09-05 | 2026-09-05 | Entrevista | — | — |
| CAN-A04 | 2026-09-05 | — | Entrevista | — | — |
| CAN-A05 | 2026-09-05 | 2026-09-05 | Entrevista | — | — |
| CAN-A06 | 2026-09-05 | 2026-09-05 | Entrevista | — | fecha de nacimiento, fotografia |
| CAN-A07 | 2026-09-05 | 2026-09-17 | Entrevista | — | — |
| CAN-A08 | 2026-09-05 | 2026-09-05 | Entrevista | — | — |
| CAN-A09 | 2026-02-01 | 2026-02-01 | No seleccionado | 2026-10-07 | — |
| CAN-A10 | 2026-09-05 | 2026-09-05 | Entrevista | — | — |
| CAN-A11 | 2026-09-05 | 2026-09-05 | Entrevista | — | — |

Lo excluido no se copia ni se usa: aquí solo se dice que llegó.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

`30-candidatos/VAC-A1/CAN-A02/foto.jpg`, `…/CAN-A02/hoja-de-vida.pdf`, `…/CAN-A04/hoja-de-vida.pdf`, `…/CAN-A06/foto.jpg`, `…/CAN-A06/hoja-de-vida.pdf`, `30-candidatos/VAC-A2/CAN-A07/hoja-de-vida.pdf`, `30-candidatos/VAC-A3/CAN-A09/hoja-de-vida.pdf`, `40-autorizaciones/registro-autorizaciones.csv`, `50-ats/exportacion-ats.csv`.

La corrida quedó registrada como `2026-11-16-privacy-check-1`. El reporte está en `estado-talento/901777654-consultores-asociados-del-cafe-sinteticos/seleccion/2026-11/reporte-privacy-check.md`. La salida está en `…/corridas/salida-privacy-check.md`.