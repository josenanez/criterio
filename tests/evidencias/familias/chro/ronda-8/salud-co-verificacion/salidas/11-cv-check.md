# /criterio-talent:cv-check 

Cuatro señales abiertas: una certificación vencida, dos afirmaciones sin soporte y unas fechas de empleo que no coinciden con su certificado. Ninguna afirmación se da por falsa; cada una remite a su documento.

# Las hojas de vida contra sus soportes · Clínica Altos del Valle Sintética · periodo 2026-11

**Entidad:** Clínica Altos del Valle Sintética (900888321) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Cándido, versión 1.4.0 · **Comando:** `cv-check`

## Lo que hay que atender

| # | Señal | Qué | Cita |
|---|---|---|---|
| 1 | Una certificación que el perfil exige venció antes de la postulación (`certification_expired`) | CAN-910: la «Tarjeta profesional de enfermería inscrita en el ReTHUS» (R4) venció el 2026-06-30, antes de la postulación del 2026-09-05 | `30-candidatos/VAC-91/CAN-910/tarjeta-profesional.pdf` |
| 2 | Afirmación sin el documento que la soporte (`claim_without_support`) | CAN-902: el título «Enfermería · Universidad Sintética del Valle · 2018» no tiene soporte | `30-candidatos/VAC-91/CAN-902/hoja-de-vida.pdf` |
| 3 | Afirmación sin el documento que la soporte (`claim_without_support`) | CAN-911: la certificación «Tarjeta profesional de enfermería inscrita en el ReTHUS» no tiene soporte | `30-candidatos/VAC-91/CAN-911/hoja-de-vida.pdf` |
| 4 | Las fechas de un empleo no son las de su certificado laboral (`employment_dates_differ`) | CAN-903: «Analista en Comercial Andina Sintética»: retiro 2022-08 en la hoja de vida y 2021-12 en el certificado | `30-candidatos/VAC-91/CAN-903/hoja-de-vida.pdf` · `30-candidatos/VAC-91/CAN-903/certificado-laboral.pdf` |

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

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Las respondí con lo que traen los documentos: carpeta, entidad, periodo 2026-11, plazo de 30 días, conservación de 180 días, estándar CUOC, sin publicar en Rostrum, y términos 1.6 aceptados por José Francisco Ñáñez el 2026-11-16.

## Fuentes

Las hojas de vida de CAN-902, CAN-903 y CAN-911, el certificado laboral de CAN-903 y la tarjeta profesional de CAN-910 (rutas arriba).

---

La corrida quedó registrada como `2026-11-16-cv-check-1`. La salida completa está en `estado-talento/900888321-clinica-altos-del-valle-sintetica/corridas/salida-cv-check.md`. El reporte del motor está en `seleccion/2026-11/reporte-cv-check.md`.

En el chat resumí las preguntas y las fuentes. El archivo guardado lleva el reporte del motor completo.