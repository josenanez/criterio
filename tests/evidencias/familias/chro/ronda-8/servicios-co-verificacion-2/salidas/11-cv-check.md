# /criterio-talent:cv-check 

Los términos de esta versión (1.6) están vigentes. Cuatro afirmaciones piden atención. Ninguna se da por falsa.

# Las hojas de vida contra sus soportes · Consultores Asociados del Café Sintéticos · periodo 2026-11

**Entidad:** Consultores Asociados del Café Sintéticos (901777654) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Cándido, versión 1.5.1 · **Comando:** `cv-check`

## Lo que hay que atender

| # | Señal | Qué | Cita |
|---|---|---|---|
| 1 | Una certificación que el perfil exige venció antes de la postulación (`certification_expired`) | CAN-A10: la certificación «Certificación vigente en gestión de procesos». El perfil la exige (R4) y venció el 2026-06-30, antes de la postulación del 2026-09-05. | `30-candidatos/VAC-A1/CAN-A10/tarjeta-profesional.pdf` |
| 2 | La hoja de vida afirma un título, una certificación o un empleo sin el documento que lo soporte (`claim_without_support`) | CAN-A02: el título «Ingeniería industrial · Universidad Sintética del Valle · 2018» no tiene el documento que lo soporte. | `30-candidatos/VAC-A1/CAN-A02/hoja-de-vida.pdf` |
| 3 | La hoja de vida afirma un título, una certificación o un empleo sin el documento que lo soporte (`claim_without_support`) | CAN-A11: la certificación «Certificación vigente en gestión de procesos» no tiene el documento que lo soporte. | `30-candidatos/VAC-A1/CAN-A11/hoja-de-vida.pdf` |
| 4 | Las fechas de un empleo en la hoja de vida no son las de su certificado laboral (`employment_dates_differ`) | CAN-A03: el empleo «Analista en Comercial Andina Sintética» figura con retiro 2022-08 en la hoja de vida y 2021-12 en el certificado. | `30-candidatos/VAC-A1/CAN-A03/hoja-de-vida.pdf` · `30-candidatos/VAC-A1/CAN-A03/certificado-laboral.pdf` |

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

La corrida quedó registrada como `2026-11-16-cv-check-1`.

**Sobre el registro de la aceptación:** `terminos` ya mostraba los términos como vigentes (aceptados en 1.5.1). Por eso no registré de nuevo la aceptación a nombre de José Francisco Ñáñez.

**Sobre el texto que ve quien lee esto:** en este mensaje abrevié las columnas «Monto», «Responsable» y «Días» de la tabla de señales, porque iban vacías (—). `salida-cv-check.md` conserva el reporte completo, tal como lo escribió el motor.