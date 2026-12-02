# /criterio-talent:cv-check 

Las afirmaciones de las hojas de vida del periodo, contrastadas con sus soportes. Ninguna se da por falsa: el reporte dice cuál no tiene soporte o no coincide.

# Las hojas de vida contra sus soportes · Consultores Asociados del Café Sintéticos · periodo 2026-11

**Entidad:** Consultores Asociados del Café Sintéticos (901777654) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Cándido, versión 1.4.0 · **Comando:** `cv-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una certificación que el perfil exige venció antes de la postulación (`certification_expired`) | CAN-A10: la certificación «Certificación vigente en gestión de procesos»: el perfil la exige (R4) y venció el 2026-06-30, antes de la postulación del 2026-09-05 | — | — | — | `30-candidatos/VAC-A1/CAN-A10/tarjeta-profesional.pdf` |
| 2 | La hoja de vida afirma un título, una certificación o un empleo sin el documento que lo soporte (`claim_without_support`) | CAN-A02: el título «Administración de empresas · Universidad Sintética del Valle · 2018» no tiene el documento que lo soporte | — | — | — | `30-candidatos/VAC-A1/CAN-A02/hoja-de-vida.pdf` |
| 3 | La hoja de vida afirma un título, una certificación o un empleo sin el documento que lo soporte (`claim_without_support`) | CAN-A11: la certificación «Certificación vigente en gestión de procesos» no tiene el documento que lo soporte | — | — | — | `30-candidatos/VAC-A1/CAN-A11/hoja-de-vida.pdf` |
| 4 | Las fechas de un empleo en la hoja de vida no son las de su certificado laboral (`employment_dates_differ`) | CAN-A03: el empleo «Analista en Comercial Andina Sintética»: retiro 2022-08 en la hoja de vida y 2021-12 en el certificado | — | — | — | `30-candidatos/VAC-A1/CAN-A03/hoja-de-vida.pdf` · `30-candidatos/VAC-A1/CAN-A03/certificado-laboral.pdf` |

## El resultado

| Candidato | Vacante | Afirmaciones |
|---|---|---|
| CAN-A01 | VAC-A1 | 3 |
| CAN-A02 | VAC-A1 | 3 |
| CAN-A03 | VAC-A1 | 3 |
| CAN-A04 | VAC-A1 | 3 |
| CAN-A05 | VAC-A1 | 3 |
| CAN-A06 | VAC-A1 | 3 |
| CAN-A07 | VAC-A2 | 2 |
| CAN-A08 | VAC-A2 | 0 |
| CAN-A09 | VAC-A3 | 2 |
| CAN-A10 | VAC-A1 | 3 |
| CAN-A11 | VAC-A1 | 3 |

Cada afirmación se contrasta con su soporte; ninguna se da por falsa: se dice cuál no tiene soporte o no coincide.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `30-candidatos/VAC-A1/CAN-A02/hoja-de-vida.pdf`
- `30-candidatos/VAC-A1/CAN-A03/certificado-laboral.pdf`
- `30-candidatos/VAC-A1/CAN-A03/hoja-de-vida.pdf`
- `30-candidatos/VAC-A1/CAN-A10/tarjeta-profesional.pdf`
- `30-candidatos/VAC-A1/CAN-A11/hoja-de-vida.pdf`

---

Los términos ya estaban vigentes y aceptados por José Francisco Ñáñez el 2026-11-16, así que no hubo que registrarlos de nuevo. La corrida quedó registrada como `2026-11-16-cv-check-1`. El reporte está en `seleccion/2026-11/reporte-cv-check.md`, y lo mostrado, en `corridas/salida-cv-check.md`.