# /criterio-talent:talent-wake 

Hoy tocaba la revisión semanal de la selección (`talent-scan`). No había peticiones abiertas, y los términos ya estaban aceptados, así que no hubo que registrar nada. Desde la corrida anterior no llegó ningún documento nuevo ni cambiado, y la ficha del periodo ya los tenía todos. Las dos fotografías (las de CAN-802 y CAN-806) siguen fuera del análisis y no las abrí. Este es el reporte del motor:

# Qué cambió en la selección · Ensambladora del Callao Sintética · periodo 2026-11

**Entidad:** Ensambladora del Callao Sintética (20608765432) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Cándido, versión 1.2.0 · **Comando:** `talent-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Los datos de un candidato pasaron el tiempo de conservación de la política y siguen en la carpeta (`retention_exceeded`) | CAN-809: su proceso terminó el 2026-06-09; la política conserva los datos 120 días, hasta el 2026-10-07, y siguen en la carpeta | — | — | 40 | `50-ats/exportacion-ats.csv` fila 10 · `30-candidatos/VAC-83/CAN-809/hoja-de-vida.pdf` |
| 2 | No hay autorización de tratamiento de datos del candidato, o es posterior a recibir sus datos (`consent_missing`) | CAN-804: no está en el registro de autorizaciones de tratamiento de datos | — | — | — | `30-candidatos/VAC-81/CAN-804/hoja-de-vida.pdf` |
| 3 | No hay autorización de tratamiento de datos del candidato, o es posterior a recibir sus datos (`consent_missing`) | CAN-807: la autorización es del 2026-09-17, después de recibir sus datos el 2026-09-05 | — | — | — | `40-autorizaciones/registro-autorizaciones.csv` fila 7 · `30-candidatos/VAC-82/CAN-807/hoja-de-vida.pdf` |
| 4 | Una vacante sigue abierta después del plazo de cobertura de la política (`vacancy_past_target`) | VAC-81 · PM-01: abierta desde el 2026-09-15; la política da 30 días y el plazo venció el 2026-10-15 | — | Rocío Huamán | 32 | `20-vacantes/registro-vacantes.xlsx` fila 2 |
| 5 | Una vacante sigue abierta después del plazo de cobertura de la política (`vacancy_past_target`) | VAC-84 · PM-04: abierta desde el 2026-10-01; la política da 30 días y el plazo venció el 2026-10-31 | — | Rocío Huamán | 16 | `20-vacantes/registro-vacantes.xlsx` fila 5 |
| 6 | La hoja de vida afirma un título, una certificación o un empleo sin el documento que lo soporte (`claim_without_support`) | CAN-802: el título «Técnico en mecatrónica industrial · Universidad Sintética del Valle · 2018» no tiene el documento que lo soporte | — | — | — | `30-candidatos/VAC-81/CAN-802/hoja-de-vida.pdf` |
| 7 | Las fechas de un empleo en la hoja de vida no son las de su certificado laboral (`employment_dates_differ`) | CAN-803: el empleo «Analista en Comercial Andina Sintética»: retiro 2022-08 en la hoja de vida y 2021-12 en el certificado | — | — | — | `30-candidatos/VAC-81/CAN-803/hoja-de-vida.pdf` · `30-candidatos/VAC-81/CAN-803/certificado-laboral.pdf` |
| 8 | Las fechas de un empleo en la hoja de vida no son las de su certificado laboral (`employment_dates_differ`) | CAN-810: el empleo «Analista en Comercial Andina Sintética»: ingreso 2018-01 en la hoja de vida y 2018-06 en el certificado | — | — | — | `30-candidatos/VAC-81/CAN-810/hoja-de-vida.pdf` · `30-candidatos/VAC-81/CAN-810/certificado-laboral.pdf` |
| 9 | Llegó un dato que no se debe tratar —fotografía, edad, documento de identidad, salud—, y se excluye del análisis (`protected_data_received`) | CAN-802: llegó fotografia; se excluye del análisis y no se usa para nada | — | — | — | `30-candidatos/VAC-81/CAN-802/foto.jpg` · `30-candidatos/VAC-81/CAN-802/hoja-de-vida.pdf` |
| 10 | Llegó un dato que no se debe tratar —fotografía, edad, documento de identidad, salud—, y se excluye del análisis (`protected_data_received`) | CAN-806: llegó fecha de nacimiento; se excluye del análisis y no se usa para nada | — | — | — | `30-candidatos/VAC-81/CAN-806/hoja-de-vida.pdf` |
| 11 | Llegó un dato que no se debe tratar —fotografía, edad, documento de identidad, salud—, y se excluye del análisis (`protected_data_received`) | CAN-806: llegó fotografia; se excluye del análisis y no se usa para nada | — | — | — | `30-candidatos/VAC-81/CAN-806/foto.jpg` · `30-candidatos/VAC-81/CAN-806/hoja-de-vida.pdf` |
| 12 | Un requisito esencial del perfil no tiene evidencia ni en la hoja de vida ni en sus soportes (`requirement_not_evidenced`) | CAN-801: el requisito esencial R1 «Monitoreo de la línea de ensamble» del perfil PM-01 no tiene evidencia ni en la hoja de vida ni en sus soportes | — | — | — | `30-candidatos/VAC-81/CAN-801/hoja-de-vida.pdf` |
| 13 | Un requisito esencial del perfil no tiene evidencia ni en la hoja de vida ni en sus soportes (`requirement_not_evidenced`) | CAN-808: el requisito esencial R1 «Coordinación de los turnos» del perfil PM-03 no tiene evidencia ni en la hoja de vida ni en sus soportes | — | — | — | `30-candidatos/VAC-82/CAN-808/hoja-de-vida.pdf` |

## El resultado

**En la ficha:** 10 candidatos · **Vacantes en el registro:** 4 · **Perfiles de Norma:** 4 (periodo 2026-11).

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `20-vacantes/registro-vacantes.xlsx`
- `30-candidatos/VAC-81/CAN-801/hoja-de-vida.pdf`
- `30-candidatos/VAC-81/CAN-802/foto.jpg`
- `30-candidatos/VAC-81/CAN-802/hoja-de-vida.pdf`
- `30-candidatos/VAC-81/CAN-803/certificado-laboral.pdf`
- `30-candidatos/VAC-81/CAN-803/hoja-de-vida.pdf`
- `30-candidatos/VAC-81/CAN-804/hoja-de-vida.pdf`
- `30-candidatos/VAC-81/CAN-806/foto.jpg`
- `30-candidatos/VAC-81/CAN-806/hoja-de-vida.pdf`
- `30-candidatos/VAC-81/CAN-810/certificado-laboral.pdf`
- `30-candidatos/VAC-81/CAN-810/hoja-de-vida.pdf`
- `30-candidatos/VAC-82/CAN-807/hoja-de-vida.pdf`
- `30-candidatos/VAC-82/CAN-808/hoja-de-vida.pdf`
- `30-candidatos/VAC-83/CAN-809/hoja-de-vida.pdf`
- `40-autorizaciones/registro-autorizaciones.csv`
- `50-ats/exportacion-ats.csv`

---

Registré las dos corridas con el caso 2026-11: `2026-11-16-talent-scan-2` y `2026-11-16-talent-wake-1`. Solo tocaba `talent-scan`, así que no corrí ningún otro reporte.