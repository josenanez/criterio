# /criterio-talent:cv-check 

Contraste de las hojas de vida del periodo 2026-11 contra sus soportes: hay tres señales por atender, un título sin soporte y dos empleos con fechas distintas a su certificado laboral. Ninguna afirmación se da por falsa.

# Las hojas de vida contra sus soportes · Ensambladora del Callao Sintética · periodo 2026-11

**Entidad:** Ensambladora del Callao Sintética (20608765432) · **Fecha de corte:** 2026-11-16 · **Agente:** Cándido, versión 1.2.0 · **Comando:** `cv-check`

## Lo que hay que atender

| # | Señal | Qué | Cita |
|---|---|---|---|
| 1 | Afirmación sin soporte (`claim_without_support`) | CAN-802: el título «Técnico en mecatrónica industrial · Universidad Sintética del Valle · 2018» no tiene el documento que lo soporte | `30-candidatos/VAC-81/CAN-802/hoja-de-vida.pdf` |
| 2 | Fechas que no coinciden (`employment_dates_differ`) | CAN-803: empleo «Analista en Comercial Andina Sintética»: retiro 2022-08 en la hoja de vida y 2021-12 en el certificado | `CAN-803/hoja-de-vida.pdf` · `CAN-803/certificado-laboral.pdf` |
| 3 | Fechas que no coinciden (`employment_dates_differ`) | CAN-810: empleo «Analista en Comercial Andina Sintética»: ingreso 2018-01 en la hoja de vida y 2018-06 en el certificado | `CAN-810/hoja-de-vida.pdf` · `CAN-810/certificado-laboral.pdf` |

## El resultado

Los candidatos van en el orden de su identificador. Cada uno trae el número de afirmaciones contrastadas.

| Candidato | Vacante | Afirmaciones |
|---|---|---|
| CAN-801 | VAC-81 | 2 |
| CAN-802 | VAC-81 | 2 |
| CAN-803 | VAC-81 | 2 |
| CAN-804 | VAC-81 | 2 |
| CAN-805 | VAC-81 | 2 |
| CAN-806 | VAC-81 | 2 |
| CAN-807 | VAC-82 | 2 |
| CAN-808 | VAC-82 | 0 |
| CAN-809 | VAC-83 | 2 |
| CAN-810 | VAC-81 | 2 |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

El reporte completo quedó en `estado-talento/20608765432-ensambladora-del-callao-sintetica/seleccion/2026-11/reporte-cv-check.md`. La corrida quedó registrada como `2026-11-16-cv-check-1`.

Una nota sobre los términos. El motor los dio por vigentes con la aceptación ya registrada en la versión 1.2.0. No corrí ningún registro nuevo a nombre de José Francisco Ñáñez.