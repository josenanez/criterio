# /criterio-talent:cv-check 

Tres afirmaciones piden atención: un título sin soporte y dos empleos cuyas fechas no coinciden con su certificado laboral. Ninguna se da por falsa.

# Las hojas de vida contra sus soportes · Operadora Petrolera del Oriente (sintética) · periodo 2026-11

**Entidad:** Operadora Petrolera del Oriente (sintética) (1792876543001) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Cándido, versión 1.4.0 · **Comando:** `cv-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | La hoja de vida afirma un título, una certificación o un empleo sin el documento que lo soporte (`claim_without_support`) | CAN-B02: el título «Tecnología en petróleos · Universidad Sintética del Valle · 2018» no tiene el documento que lo soporte | — | — | — | `30-candidatos/VAC-B1/CAN-B02/hoja-de-vida.pdf` |
| 2 | Las fechas de un empleo en la hoja de vida no son las de su certificado laboral (`employment_dates_differ`) | CAN-B03: el empleo «Analista en Comercial Andina Sintética»: retiro 2022-08 en la hoja de vida y 2021-12 en el certificado | — | — | — | `30-candidatos/VAC-B1/CAN-B03/hoja-de-vida.pdf` · `30-candidatos/VAC-B1/CAN-B03/certificado-laboral.pdf` |
| 3 | Las fechas de un empleo en la hoja de vida no son las de su certificado laboral (`employment_dates_differ`) | CAN-B10: el empleo «Analista en Comercial Andina Sintética»: ingreso 2018-01 en la hoja de vida y 2018-06 en el certificado | — | — | — | `30-candidatos/VAC-B1/CAN-B10/hoja-de-vida.pdf` · `30-candidatos/VAC-B1/CAN-B10/certificado-laboral.pdf` |

## El resultado

| Candidato | Vacante | Afirmaciones |
|---|---|---|
| CAN-B01 | VAC-B1 | 2 |
| CAN-B02 | VAC-B1 | 2 |
| CAN-B03 | VAC-B1 | 2 |
| CAN-B04 | VAC-B1 | 2 |
| CAN-B05 | VAC-B1 | 2 |
| CAN-B06 | VAC-B1 | 2 |
| CAN-B07 | VAC-B2 | 2 |
| CAN-B08 | VAC-B2 | 0 |
| CAN-B09 | VAC-B3 | 2 |
| CAN-B10 | VAC-B1 | 2 |

Cada afirmación se contrasta con su soporte; ninguna se da por falsa: se dice cuál no tiene soporte o no coincide.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `30-candidatos/VAC-B1/CAN-B02/hoja-de-vida.pdf`
- `30-candidatos/VAC-B1/CAN-B03/certificado-laboral.pdf`
- `30-candidatos/VAC-B1/CAN-B03/hoja-de-vida.pdf`
- `30-candidatos/VAC-B1/CAN-B10/certificado-laboral.pdf`
- `30-candidatos/VAC-B1/CAN-B10/hoja-de-vida.pdf`

La corrida quedó registrada como `2026-11-16-cv-check-1`. Usé la ficha del periodo 2026-11 que ya había dejado `talent-scan`, sin modificarla.