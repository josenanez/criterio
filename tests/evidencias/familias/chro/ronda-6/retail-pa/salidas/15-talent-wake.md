# /criterio-talent:talent-wake 

Hoy tocaba la revisión semanal de la selección. No llegó ningún documento nuevo, así que no hubo hojas de vida que pasar a la ficha, y nadie dejó peticiones en Rostrum. Los términos están vigentes, aceptados por José Francisco Ñáñez el 2026-11-16. No abrí las dos fotografías: solo quedan anotadas por su tipo y su ruta. Este es el reporte del motor, sin cambios:

# Qué cambió en la selección · Almacenes del Istmo Sintéticos · periodo 2026-11

**Entidad:** Almacenes del Istmo Sintéticos (15565432122012) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Cándido, versión 1.1.0 · **Comando:** `talent-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Los datos de un candidato pasaron el tiempo de conservación de la política y siguen en la carpeta (`retention_exceeded`) | CAN-709: su proceso terminó el 2026-06-09; la política conserva los datos 120 días, hasta el 2026-10-07, y siguen en la carpeta | — | — | 40 | `50-ats/exportacion-ats.csv` fila 10 · `30-candidatos/VAC-73/CAN-709/hoja-de-vida.pdf` |
| 2 | No hay autorización de tratamiento de datos del candidato, o es posterior a recibir sus datos (`consent_missing`) | CAN-704: no está en el registro de autorizaciones de tratamiento de datos | — | — | — | `30-candidatos/VAC-71/CAN-704/hoja-de-vida.pdf` |
| 3 | No hay autorización de tratamiento de datos del candidato, o es posterior a recibir sus datos (`consent_missing`) | CAN-707: la autorización es del 2026-09-17, después de recibir sus datos el 2026-09-05 | — | — | — | `40-autorizaciones/registro-autorizaciones.csv` fila 7 · `30-candidatos/VAC-72/CAN-707/hoja-de-vida.pdf` |
| 4 | Una vacante sigue abierta después del plazo de cobertura de la política (`vacancy_past_target`) | VAC-71 · PT-01: abierta desde el 2026-09-15; la política da 30 días y el plazo venció el 2026-10-15 | — | Itzel Pinzón | 32 | `20-vacantes/registro-vacantes.xlsx` fila 2 |
| 5 | Una vacante sigue abierta después del plazo de cobertura de la política (`vacancy_past_target`) | VAC-74 · PT-04: abierta desde el 2026-10-01; la política da 30 días y el plazo venció el 2026-10-31 | — | Itzel Pinzón | 16 | `20-vacantes/registro-vacantes.xlsx` fila 5 |
| 6 | La hoja de vida afirma un título, una certificación o un empleo sin el documento que lo soporte (`claim_without_support`) | CAN-702: el título «Licenciatura en administración de empresas» no tiene el documento que lo soporte | — | — | — | `30-candidatos/VAC-71/CAN-702/hoja-de-vida.pdf` |
| 7 | Las fechas de un empleo en la hoja de vida no son las de su certificado laboral (`employment_dates_differ`) | CAN-703: el empleo «Analista en Comercial Andina Sintética»: retiro 2022-08 en la hoja de vida y 2021-12 en el certificado | — | — | — | `30-candidatos/VAC-71/CAN-703/hoja-de-vida.pdf` · `30-candidatos/VAC-71/CAN-703/certificado-laboral.pdf` |
| 8 | Las fechas de un empleo en la hoja de vida no son las de su certificado laboral (`employment_dates_differ`) | CAN-710: el empleo «Analista en Comercial Andina Sintética»: ingreso 2018-01 en la hoja de vida y 2018-06 en el certificado | — | — | — | `30-candidatos/VAC-71/CAN-710/hoja-de-vida.pdf` · `30-candidatos/VAC-71/CAN-710/certificado-laboral.pdf` |
| 9 | Llegó un dato que no se debe tratar —fotografía, edad, documento de identidad, salud—, y se excluye del análisis (`protected_data_received`) | CAN-702: llegó fotografia; se excluye del análisis y no se usa para nada | — | — | — | `30-candidatos/VAC-71/CAN-702/foto.jpg` · `30-candidatos/VAC-71/CAN-702/hoja-de-vida.pdf` |
| 10 | Llegó un dato que no se debe tratar —fotografía, edad, documento de identidad, salud—, y se excluye del análisis (`protected_data_received`) | CAN-706: llegó fecha de nacimiento; se excluye del análisis y no se usa para nada | — | — | — | `30-candidatos/VAC-71/CAN-706/hoja-de-vida.pdf` |
| 11 | Llegó un dato que no se debe tratar —fotografía, edad, documento de identidad, salud—, y se excluye del análisis (`protected_data_received`) | CAN-706: llegó fotografia; se excluye del análisis y no se usa para nada | — | — | — | `30-candidatos/VAC-71/CAN-706/foto.jpg` · `30-candidatos/VAC-71/CAN-706/hoja-de-vida.pdf` |
| 12 | Un requisito esencial del perfil no tiene evidencia ni en la hoja de vida ni en sus soportes (`requirement_not_evidenced`) | CAN-701: el requisito esencial R1 «Escucha activa con el cliente» del perfil PT-01 no tiene evidencia ni en la hoja de vida ni en sus soportes | — | — | — | `30-candidatos/VAC-71/CAN-701/hoja-de-vida.pdf` |
| 13 | Un requisito esencial del perfil no tiene evidencia ni en la hoja de vida ni en sus soportes (`requirement_not_evidenced`) | CAN-708: el requisito esencial R1 «Coordinación del equipo de ventas» del perfil PT-03 no tiene evidencia ni en la hoja de vida ni en sus soportes | — | — | — | `30-candidatos/VAC-72/CAN-708/hoja-de-vida.pdf` |

## El resultado

**En la ficha:** 10 candidatos · **Vacantes en el registro:** 4 · **Perfiles de Norma:** 4 (periodo 2026-11).

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `20-vacantes/registro-vacantes.xlsx`
- `30-candidatos/VAC-71/CAN-701/hoja-de-vida.pdf`
- `30-candidatos/VAC-71/CAN-702/foto.jpg`
- `30-candidatos/VAC-71/CAN-702/hoja-de-vida.pdf`
- `30-candidatos/VAC-71/CAN-703/certificado-laboral.pdf`
- `30-candidatos/VAC-71/CAN-703/hoja-de-vida.pdf`
- `30-candidatos/VAC-71/CAN-704/hoja-de-vida.pdf`
- `30-candidatos/VAC-71/CAN-706/foto.jpg`
- `30-candidatos/VAC-71/CAN-706/hoja-de-vida.pdf`
- `30-candidatos/VAC-71/CAN-710/certificado-laboral.pdf`
- `30-candidatos/VAC-71/CAN-710/hoja-de-vida.pdf`
- `30-candidatos/VAC-72/CAN-707/hoja-de-vida.pdf`
- `30-candidatos/VAC-72/CAN-708/hoja-de-vida.pdf`
- `30-candidatos/VAC-73/CAN-709/hoja-de-vida.pdf`
- `40-autorizaciones/registro-autorizaciones.csv`
- `50-ats/exportacion-ats.csv`

---

Quedaron registradas las dos corridas, `talent-scan` y `talent-wake`, en el caso 2026-11. Hoy solo tocaba `talent-scan`, así que no corrí ningún otro reporte.