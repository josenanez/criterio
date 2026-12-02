# /criterio-talent:cv-check 

Los términos estaban vigentes (versión 1.6, aceptada el 2026-11-16 por José Francisco Ñáñez), así que el reporte se produjo sin pedir nada más. La corrida de `cv-check` para el periodo 2026-11 quedó registrada como `2026-11-16-cv-check-1`.

# Las hojas de vida contra sus soportes · Clínica Altos del Valle Sintética · periodo 2026-11

**Entidad:** Clínica Altos del Valle Sintética (900888321) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Cándido, versión 1.4.0 · **Comando:** `cv-check`

## Lo que hay que atender

| # | Señal | Qué | Cita |
|---|---|---|---|
| 1 | Una certificación que el perfil exige venció antes de la postulación (`certification_expired`) | CAN-910: la certificación «Tarjeta profesional de enfermería inscrita en el ReTHUS»: el perfil la exige (R4) y venció el 2026-06-30, antes de la postulación del 2026-09-05 | `30-candidatos/VAC-91/CAN-910/tarjeta-profesional.pdf` |
| 2 | La hoja de vida afirma un título, una certificación o un empleo sin el documento que lo soporte (`claim_without_support`) | CAN-902: el título «Enfermería · Universidad Sintética del Valle · 2018» no tiene el documento que lo soporte | `30-candidatos/VAC-91/CAN-902/hoja-de-vida.pdf` |
| 3 | La hoja de vida afirma un título, una certificación o un empleo sin el documento que lo soporte (`claim_without_support`) | CAN-911: la certificación «Tarjeta profesional de enfermería inscrita en el ReTHUS» no tiene el documento que lo soporte | `30-candidatos/VAC-91/CAN-911/hoja-de-vida.pdf` |
| 4 | Las fechas de un empleo en la hoja de vida no son las de su certificado laboral (`employment_dates_differ`) | CAN-903: el empleo «Analista en Comercial Andina Sintética»: retiro 2022-08 en la hoja de vida y 2021-12 en el certificado | `30-candidatos/VAC-91/CAN-903/hoja-de-vida.pdf` · `30-candidatos/VAC-91/CAN-903/certificado-laboral.pdf` |

## El resultado

| Candidato | Vacante | Afirmaciones |
|---|---|---|
| CAN-901 | VAC-91 | 3 |
| CAN-902 | VAC-91 | 3 |
| CAN-903 | VAC-91 | 3 |
| CAN-904 | VAC-91 | 3 |
| CAN-905 | VAC-91 | 3 |
| CAN-906 | VAC-91 | 3 |
| CAN-907 | VAC-92 | 2 |
| CAN-908 | VAC-92 | 0 |
| CAN-909 | VAC-93 | 2 |
| CAN-910 | VAC-91 | 3 |
| CAN-911 | VAC-91 | 3 |

Cada afirmación se contrasta con su soporte; ninguna se da por falsa: se dice cuál no tiene soporte o no coincide.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `30-candidatos/VAC-91/CAN-902/hoja-de-vida.pdf`
- `30-candidatos/VAC-91/CAN-903/certificado-laboral.pdf`
- `30-candidatos/VAC-91/CAN-903/hoja-de-vida.pdf`
- `30-candidatos/VAC-91/CAN-910/tarjeta-profesional.pdf`
- `30-candidatos/VAC-91/CAN-911/hoja-de-vida.pdf`

El reporte completo está en `seleccion/2026-11/reporte-cv-check.md` dentro de la carpeta de estado, y la salida mostrada en `corridas/salida-cv-check.md`.

Tres notas sobre la corrida:
- **Qué es y qué no es:** cada señal dice qué soporte falta o qué no coincide. Ninguna da por falsa una afirmación ni decide sobre una persona.
- **Columnas sin dato:** las de monto, responsable y días van vacías en las cuatro señales porque este reporte no las calcula, así que las omití aquí. El reporte original las trae.
- **Preguntas:** no hubo ninguna que responder.