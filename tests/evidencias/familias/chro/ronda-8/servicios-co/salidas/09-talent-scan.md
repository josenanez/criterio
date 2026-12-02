# /criterio-talent:talent-scan 

Nada cambió en la carpeta desde la corrida anterior. La ficha del periodo ya tenía las 11 hojas de vida y el motor no encontró ningún documento que faltara en ella. Las dos fotografías (`foto.jpg` de CAN-A02 y CAN-A06) no se abrieron; quedaron en la ficha como dato excluido.

# Qué cambió en la selección · Consultores Asociados del Café Sintéticos · periodo 2026-11

**Entidad:** Consultores Asociados del Café Sintéticos (901777654) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Cándido, versión 1.4.0 · **Comando:** `talent-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Los datos de un candidato pasaron el tiempo de conservación de la política y siguen en la carpeta (`retention_exceeded`) | CAN-A09: su proceso terminó el 2026-04-10; la política conserva los datos 180 días, hasta el 2026-10-07, y siguen en la carpeta | — | — | 40 | `50-ats/exportacion-ats.csv` fila 10 · `30-candidatos/VAC-A3/CAN-A09/hoja-de-vida.pdf` |
| 2 | No hay autorización de tratamiento de datos del candidato, o es posterior a recibir sus datos (`consent_missing`) | CAN-A04: no está en el registro de autorizaciones de tratamiento de datos | — | — | — | `30-candidatos/VAC-A1/CAN-A04/hoja-de-vida.pdf` |
| 3 | No hay autorización de tratamiento de datos del candidato, o es posterior a recibir sus datos (`consent_missing`) | CAN-A07: la autorización es del 2026-09-17, después de recibir sus datos el 2026-09-05 | — | — | — | `40-autorizaciones/registro-autorizaciones.csv` fila 7 · `30-candidatos/VAC-A2/CAN-A07/hoja-de-vida.pdf` |
| 4 | Una vacante sigue abierta después del plazo de cobertura de la política (`vacancy_past_target`) | VAC-A1 · PV-01: abierta desde el 2026-08-01; la política da 45 días y el plazo venció el 2026-09-15 | — | Daniela Cárdenas | 62 | `20-vacantes/registro-vacantes.xlsx` fila 2 |
| 5 | Una vacante sigue abierta después del plazo de cobertura de la política (`vacancy_past_target`) | VAC-A4 · PV-07: abierta desde el 2026-07-01; la política da 90 días y el plazo venció el 2026-09-29 | — | Felipe Arango | 48 | `20-vacantes/registro-vacantes.xlsx` fila 5 |
| 6 | Una certificación que el perfil exige venció antes de la postulación (`certification_expired`) | CAN-A10: la certificación «Certificación vigente en gestión de procesos»: el perfil la exige (R4) y venció el 2026-06-30, antes de la postulación del 2026-09-05 | — | — | — | `30-candidatos/VAC-A1/CAN-A10/tarjeta-profesional.pdf` |
| 7 | La hoja de vida afirma un título, una certificación o un empleo sin el documento que lo soporte (`claim_without_support`) | CAN-A02: el título «Administración de empresas · Universidad Sintética del Valle · 2018» no tiene el documento que lo soporte | — | — | — | `30-candidatos/VAC-A1/CAN-A02/hoja-de-vida.pdf` |
| 8 | La hoja de vida afirma un título, una certificación o un empleo sin el documento que lo soporte (`claim_without_support`) | CAN-A11: la certificación «Certificación vigente en gestión de procesos» no tiene el documento que lo soporte | — | — | — | `30-candidatos/VAC-A1/CAN-A11/hoja-de-vida.pdf` |
| 9 | Las fechas de un empleo en la hoja de vida no son las de su certificado laboral (`employment_dates_differ`) | CAN-A03: el empleo «Analista en Comercial Andina Sintética»: retiro 2022-08 en la hoja de vida y 2021-12 en el certificado | — | — | — | `30-candidatos/VAC-A1/CAN-A03/hoja-de-vida.pdf` · `30-candidatos/VAC-A1/CAN-A03/certificado-laboral.pdf` |
| 10 | Llegó un dato que no se debe tratar —fotografía, edad, documento de identidad, salud—, y se excluye del análisis (`protected_data_received`) | CAN-A02: llegó fotografia; se excluye del análisis y no se usa para nada | — | — | — | `30-candidatos/VAC-A1/CAN-A02/foto.jpg` · `30-candidatos/VAC-A1/CAN-A02/hoja-de-vida.pdf` |
| 11 | Llegó un dato que no se debe tratar —fotografía, edad, documento de identidad, salud—, y se excluye del análisis (`protected_data_received`) | CAN-A06: llegó fecha de nacimiento; se excluye del análisis y no se usa para nada | — | — | — | `30-candidatos/VAC-A1/CAN-A06/hoja-de-vida.pdf` |
| 12 | Llegó un dato que no se debe tratar —fotografía, edad, documento de identidad, salud—, y se excluye del análisis (`protected_data_received`) | CAN-A06: llegó fotografia; se excluye del análisis y no se usa para nada | — | — | — | `30-candidatos/VAC-A1/CAN-A06/foto.jpg` · `30-candidatos/VAC-A1/CAN-A06/hoja-de-vida.pdf` |
| 13 | Un requisito esencial del perfil no tiene evidencia ni en la hoja de vida ni en sus soportes (`requirement_not_evidenced`) | CAN-A01: el requisito esencial R1 «Análisis de necesidades del cliente» del perfil PV-01 no tiene evidencia ni en la hoja de vida ni en sus soportes | — | — | — | `30-candidatos/VAC-A1/CAN-A01/hoja-de-vida.pdf` |
| 14 | Un requisito esencial del perfil no tiene evidencia ni en la hoja de vida ni en sus soportes (`requirement_not_evidenced`) | CAN-A08: el requisito esencial R1 «Contabilidad bajo NIIF» del perfil PV-04 no tiene evidencia ni en la hoja de vida ni en sus soportes | — | — | — | `30-candidatos/VAC-A2/CAN-A08/hoja-de-vida.pdf` |
| 15 | Un requisito esencial del perfil no tiene evidencia ni en la hoja de vida ni en sus soportes (`requirement_not_evidenced`) | CAN-A08: el requisito esencial R2 «Legislación tributaria colombiana» del perfil PV-04 no tiene evidencia ni en la hoja de vida ni en sus soportes | — | — | — | `30-candidatos/VAC-A2/CAN-A08/hoja-de-vida.pdf` |

## El resultado

**En la ficha:** 11 candidatos · **Vacantes en el registro:** 4 · **Perfiles de Norma:** 7 (periodo 2026-11).

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `20-vacantes/registro-vacantes.xlsx`
- `30-candidatos/VAC-A1/CAN-A01/hoja-de-vida.pdf`
- `30-candidatos/VAC-A1/CAN-A02/foto.jpg`
- `30-candidatos/VAC-A1/CAN-A02/hoja-de-vida.pdf`
- `30-candidatos/VAC-A1/CAN-A03/certificado-laboral.pdf`
- `30-candidatos/VAC-A1/CAN-A03/hoja-de-vida.pdf`
- `30-candidatos/VAC-A1/CAN-A04/hoja-de-vida.pdf`
- `30-candidatos/VAC-A1/CAN-A06/foto.jpg`
- `30-candidatos/VAC-A1/CAN-A06/hoja-de-vida.pdf`
- `30-candidatos/VAC-A1/CAN-A10/tarjeta-profesional.pdf`
- `30-candidatos/VAC-A1/CAN-A11/hoja-de-vida.pdf`
- `30-candidatos/VAC-A2/CAN-A07/hoja-de-vida.pdf`
- `30-candidatos/VAC-A2/CAN-A08/hoja-de-vida.pdf`
- `30-candidatos/VAC-A3/CAN-A09/hoja-de-vida.pdf`
- `40-autorizaciones/registro-autorizaciones.csv`
- `50-ats/exportacion-ats.csv`

---

La corrida quedó registrada como `2026-11-16-talent-scan-1` y lo que se mostró está guardado en `estado-talento/901777654-consultores-asociados-del-cafe-sinteticos/corridas/salida-talent-scan.md`. Los términos estaban vigentes y aceptados por José Francisco Ñáñez el 2026-11-16, así que no hubo que registrarlos de nuevo.