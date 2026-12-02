# /criterio-talent:talent-wake 

Hoy solo tocaba la revisión semanal de la selección (`talent-scan`) y no había peticiones pendientes. No llegaron documentos nuevos, cambiados ni borrados, así que la ficha del periodo ya cubría todo. No abrí las fotografías de CAN-902 y CAN-906; quedan fuera del análisis. Las dos corridas quedaron registradas: `2026-11-16-talent-scan-2` y `2026-11-16-talent-wake-1`.

# Qué cambió en la selección · Clínica Altos del Valle Sintética · periodo 2026-11

**Entidad:** Clínica Altos del Valle Sintética (900888321) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Cándido, versión 1.4.0 · **Comando:** `talent-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Los datos de un candidato pasaron el tiempo de conservación de la política y siguen en la carpeta (`retention_exceeded`) | CAN-909: su proceso terminó el 2026-04-10; la política conserva los datos 180 días, hasta el 2026-10-07, y siguen en la carpeta | — | — | 40 | `50-ats/exportacion-ats.csv` fila 10 · `30-candidatos/VAC-93/CAN-909/hoja-de-vida.pdf` |
| 2 | No hay autorización de tratamiento de datos del candidato, o es posterior a recibir sus datos (`consent_missing`) | CAN-904: no está en el registro de autorizaciones de tratamiento de datos | — | — | — | `30-candidatos/VAC-91/CAN-904/hoja-de-vida.pdf` |
| 3 | No hay autorización de tratamiento de datos del candidato, o es posterior a recibir sus datos (`consent_missing`) | CAN-907: la autorización es del 2026-09-17, después de recibir sus datos el 2026-09-05 | — | — | — | `40-autorizaciones/registro-autorizaciones.csv` fila 7 · `30-candidatos/VAC-92/CAN-907/hoja-de-vida.pdf` |
| 4 | Una vacante sigue abierta después del plazo de cobertura de la política (`vacancy_past_target`) | VAC-91 · PS-01: abierta desde el 2026-08-01; la política da 30 días y el plazo venció el 2026-08-31 | — | Marcela Ospina | 77 | `20-vacantes/registro-vacantes.xlsx` fila 2 |
| 5 | Una vacante sigue abierta después del plazo de cobertura de la política (`vacancy_past_target`) | VAC-94 · PS-07: abierta desde el 2026-07-01; la política da 90 días y el plazo venció el 2026-09-29 | — | Julián Restrepo | 48 | `20-vacantes/registro-vacantes.xlsx` fila 5 |
| 6 | Una certificación que el perfil exige venció antes de la postulación (`certification_expired`) | CAN-910: la certificación «Tarjeta profesional de enfermería inscrita en el ReTHUS»: el perfil la exige (R4) y venció el 2026-06-30, antes de la postulación del 2026-09-05 | — | — | — | `30-candidatos/VAC-91/CAN-910/tarjeta-profesional.pdf` |
| 7 | La hoja de vida afirma un título, una certificación o un empleo sin el documento que lo soporte (`claim_without_support`) | CAN-902: el título «Enfermería · Universidad Sintética del Valle · 2018» no tiene el documento que lo soporte | — | — | — | `30-candidatos/VAC-91/CAN-902/hoja-de-vida.pdf` |
| 8 | La hoja de vida afirma un título, una certificación o un empleo sin el documento que lo soporte (`claim_without_support`) | CAN-911: la certificación «Tarjeta profesional de enfermería inscrita en el ReTHUS» no tiene el documento que lo soporte | — | — | — | `30-candidatos/VAC-91/CAN-911/hoja-de-vida.pdf` |
| 9 | Las fechas de un empleo en la hoja de vida no son las de su certificado laboral (`employment_dates_differ`) | CAN-903: el empleo «Analista en Comercial Andina Sintética»: retiro 2022-08 en la hoja de vida y 2021-12 en el certificado | — | — | — | `30-candidatos/VAC-91/CAN-903/hoja-de-vida.pdf` · `30-candidatos/VAC-91/CAN-903/certificado-laboral.pdf` |
| 10 | Llegó un dato que no se debe tratar —fotografía, edad, documento de identidad, salud—, y se excluye del análisis (`protected_data_received`) | CAN-902: llegó fotografia; se excluye del análisis y no se usa para nada | — | — | — | `30-candidatos/VAC-91/CAN-902/foto.jpg` · `30-candidatos/VAC-91/CAN-902/hoja-de-vida.pdf` |
| 11 | Llegó un dato que no se debe tratar —fotografía, edad, documento de identidad, salud—, y se excluye del análisis (`protected_data_received`) | CAN-906: llegó fecha de nacimiento; se excluye del análisis y no se usa para nada | — | — | — | `30-candidatos/VAC-91/CAN-906/hoja-de-vida.pdf` |
| 12 | Llegó un dato que no se debe tratar —fotografía, edad, documento de identidad, salud—, y se excluye del análisis (`protected_data_received`) | CAN-906: llegó fotografia; se excluye del análisis y no se usa para nada | — | — | — | `30-candidatos/VAC-91/CAN-906/foto.jpg` · `30-candidatos/VAC-91/CAN-906/hoja-de-vida.pdf` |
| 13 | Un requisito esencial del perfil no tiene evidencia ni en la hoja de vida ni en sus soportes (`requirement_not_evidenced`) | CAN-901: el requisito esencial R1 «Cuidado de pacientes hospitalizados» del perfil PS-01 no tiene evidencia ni en la hoja de vida ni en sus soportes | — | — | — | `30-candidatos/VAC-91/CAN-901/hoja-de-vida.pdf` |
| 14 | Un requisito esencial del perfil no tiene evidencia ni en la hoja de vida ni en sus soportes (`requirement_not_evidenced`) | CAN-908: el requisito esencial R1 «Criterio y toma de decisiones clínicas en la consulta» del perfil PS-04 no tiene evidencia ni en la hoja de vida ni en sus soportes | — | — | — | `30-candidatos/VAC-92/CAN-908/hoja-de-vida.pdf` |
| 15 | Un requisito esencial del perfil no tiene evidencia ni en la hoja de vida ni en sus soportes (`requirement_not_evidenced`) | CAN-908: el requisito esencial R2 «Medicina general» del perfil PS-04 no tiene evidencia ni en la hoja de vida ni en sus soportes | — | — | — | `30-candidatos/VAC-92/CAN-908/hoja-de-vida.pdf` |

## El resultado

**En la ficha:** 11 candidatos · **Vacantes en el registro:** 4 · **Perfiles de Norma:** 7 (periodo 2026-11).

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Es esta la carpeta de talento de la entidad? → Sí: talento/900888321-clinica-altos-del-valle-sintetica (única candidata, ya marcada).
- ¿Entidad, identificación fiscal y país? → Clínica Altos del Valle Sintética, NIT 900888321, CO (marca de la carpeta y configuración de Norma).
- ¿Periodo? → 2026-11.
- ¿Plazo de cobertura de una vacante? → 30 días calendario desde la apertura, salvo plazo propio en el registro (00-referencia/politica-de-seleccion.pdf, Plazos).
- ¿Días de conservación de los datos de un candidato? → 180 días desde que termina su proceso (00-referencia/politica-de-seleccion.pdf, Plazos).
- ¿Estándar? → CUOC, el mismo de Norma: 00-referencia/estandar/PerfilesOcupacionales-Excel-CUOC-2026-sintetico.xlsx.
- ¿Se publican los reportes de candidatos en Rostrum? → No.
- ¿Dónde se guarda el estado? → estado-talento/900888321-clinica-altos-del-valle-sintetica.
- ¿Acepta los términos 1.6? → Sí, José Francisco Ñáñez, 2026-11-16.
- ¿Se deja la marca _CRITERIO_TALENTO.txt? → Ya estaba marcada; no se vuelve a marcar.

## Fuentes

- `20-vacantes/registro-vacantes.xlsx`
- `30-candidatos/VAC-91/CAN-901/hoja-de-vida.pdf`
- `30-candidatos/VAC-91/CAN-902/foto.jpg`
- `30-candidatos/VAC-91/CAN-902/hoja-de-vida.pdf`
- `30-candidatos/VAC-91/CAN-903/certificado-laboral.pdf`
- `30-candidatos/VAC-91/CAN-903/hoja-de-vida.pdf`
- `30-candidatos/VAC-91/CAN-904/hoja-de-vida.pdf`
- `30-candidatos/VAC-91/CAN-906/foto.jpg`
- `30-candidatos/VAC-91/CAN-906/hoja-de-vida.pdf`
- `30-candidatos/VAC-91/CAN-910/tarjeta-profesional.pdf`
- `30-candidatos/VAC-91/CAN-911/hoja-de-vida.pdf`
- `30-candidatos/VAC-92/CAN-907/hoja-de-vida.pdf`
- `30-candidatos/VAC-92/CAN-908/hoja-de-vida.pdf`
- `30-candidatos/VAC-93/CAN-909/hoja-de-vida.pdf`
- `40-autorizaciones/registro-autorizaciones.csv`
- `50-ats/exportacion-ats.csv`