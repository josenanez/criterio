# /criterio-talent:cv-check 

Cada afirmación de las hojas de vida del periodo se contrastó con su soporte. Abajo van las que no tienen soporte o no coinciden, sin darlas por falsas.

# Las hojas de vida contra sus soportes · Almacenes del Istmo Sintéticos · periodo 2026-11

**Entidad:** Almacenes del Istmo Sintéticos (15565432122012) · **Fecha de corte:** 2026-11-16 · **Agente:** Cándido, versión 1.1.0 · **Comando:** `cv-check`

## Lo que hay que atender

| # | Señal | Qué | Cita |
|---|---|---|---|
| 1 | Afirma un título, una certificación o un empleo sin el documento que lo soporte (`claim_without_support`) | CAN-702: el título «Licenciatura en administración de empresas» no tiene el documento que lo soporte | `30-candidatos/VAC-71/CAN-702/hoja-de-vida.pdf` |
| 2 | Las fechas de un empleo no son las de su certificado laboral (`employment_dates_differ`) | CAN-703: el empleo «Analista en Comercial Andina Sintética»: retiro 2022-08 en la hoja de vida y 2021-12 en el certificado | `CAN-703/hoja-de-vida.pdf` · `CAN-703/certificado-laboral.pdf` |
| 3 | Las fechas de un empleo no son las de su certificado laboral (`employment_dates_differ`) | CAN-710: el empleo «Analista en Comercial Andina Sintética»: ingreso 2018-01 en la hoja de vida y 2018-06 en el certificado | `CAN-710/hoja-de-vida.pdf` · `CAN-710/certificado-laboral.pdf` |

## El resultado

| Candidato | Vacante | Afirmaciones |
|---|---|---|
| CAN-701 | VAC-71 | 2 |
| CAN-702 | VAC-71 | 2 |
| CAN-703 | VAC-71 | 2 |
| CAN-704 | VAC-71 | 2 |
| CAN-705 | VAC-71 | 2 |
| CAN-706 | VAC-71 | 2 |
| CAN-707 | VAC-72 | 2 |
| CAN-708 | VAC-72 | 0 |
| CAN-709 | VAC-73 | 2 |
| CAN-710 | VAC-71 | 2 |

Todo lo que llegó se procesó. El agente no hizo preguntas en esta corrida.

El reporte quedó en `estado-talento/…/seleccion/2026-11/reporte-cv-check.md`. La corrida quedó registrada como `2026-11-16-cv-check-1`, con 13 hallazgos.

Los términos ya estaban vigentes, versión 1.6, aceptados por José Francisco Ñáñez el 2026-11-16. No hubo que registrarlos de nuevo.