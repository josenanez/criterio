# /criterio-talent:talent-scan 

Los términos están vigentes: los aceptó José Francisco Ñáñez el 2026-11-16. El inventario no trae documentos nuevos, cambiados ni borrados frente a la corrida anterior. Las hojas de vida de `30-candidatos/` ya estaban en la ficha del periodo, así que no hubo nada que convertir. No abrí las dos fotografías (`foto.jpg` de CAN-C02 y de CAN-C06) y el motor las deja fuera del análisis.

# Qué cambió en la selección · Banco Bandeirante Sintético · periodo 2026-11

**Entidad:** Banco Bandeirante Sintético (23456789000155) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Cándido, versión 1.5.2 · **Comando:** `talent-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Los datos de un candidato pasaron el tiempo de conservación de la política y siguen en la carpeta (`retention_exceeded`) | CAN-C09: su proceso terminó el 2026-04-10; la política conserva los datos 180 días, hasta el 2026-10-07, y siguen en la carpeta | — | — | 40 | `50-ats/exportacao-ats-gupy.csv` fila 10 · `30-candidatos/VAC-03/CAN-C09/hoja-de-vida.pdf` |
| 2 | No hay autorización de tratamiento de datos del candidato, o es posterior a recibir sus datos (`consent_missing`) | CAN-C04: no está en el registro de autorizaciones de tratamiento de datos | — | — | — | `30-candidatos/VAC-01/CAN-C04/hoja-de-vida.pdf` |
| 3 | No hay autorización de tratamiento de datos del candidato, o es posterior a recibir sus datos (`consent_missing`) | CAN-C07: la autorización es del 2026-09-17, después de recibir sus datos el 2026-09-05 | — | — | — | `40-autorizaciones/registro-autorizacoes.csv` fila 7 · `30-candidatos/VAC-02/CAN-C07/hoja-de-vida.pdf` |
| 4 | Una vacante sigue abierta después del plazo de cobertura de la política (`vacancy_past_target`) | VAC-01 · PC-01: abierta desde el 2026-08-01; la política da 45 días y el plazo venció el 2026-09-15 | — | Lúcia Pereira | 62 | `20-vacantes/registro-vagas.xlsx` fila 2 |
| 5 | Una vacante sigue abierta después del plazo de cobertura de la política (`vacancy_past_target`) | VAC-04 · PC-01: abierta desde el 2026-07-01; la política da 90 días y el plazo venció el 2026-09-29 | — | André Moraes | 48 | `20-vacantes/registro-vagas.xlsx` fila 5 |
| 6 | Una certificación que el perfil exige venció antes de la postulación (`certification_expired`) | CAN-C10: la certificación «Registro ativo no Conselho Regional de Contabilidade (CRC)»: el perfil la exige (R4) y venció el 2026-06-30, antes de la postulación del 2026-09-05 | — | — | — | `30-candidatos/VAC-01/CAN-C10/tarjeta-profesional.pdf` |
| 7 | La hoja de vida afirma un título, una certificación o un empleo sin el documento que lo soporte (`claim_without_support`) | CAN-C02: el título «Ciências Contábeis · Universidade Sintética do Vale · 2018» no tiene el documento que lo soporte | — | — | — | `30-candidatos/VAC-01/CAN-C02/hoja-de-vida.pdf` |
| 8 | La hoja de vida afirma un título, una certificación o un empleo sin el documento que lo soporte (`claim_without_support`) | CAN-C11: la certificación «Registro ativo no Conselho Regional de Contabilidade (CRC)» no tiene el documento que lo soporte | — | — | — | `30-candidatos/VAC-01/CAN-C11/hoja-de-vida.pdf` |
| 9 | Las fechas de un empleo en la hoja de vida no son las de su certificado laboral (`employment_dates_differ`) | CAN-C03: el empleo «Analista na Comercial Paulista Sintética»: retiro 2022-08 en la hoja de vida y 2021-12 en el certificado | — | — | — | `30-candidatos/VAC-01/CAN-C03/hoja-de-vida.pdf` · `30-candidatos/VAC-01/CAN-C03/certificado-laboral.pdf` |
| 10 | Una vacante se abrió sin las aprobaciones que pide la política de selección (`vacancy_without_approval`) | VAC-02 · PC-04: registra 1 aprobación (APV-DIR-02) y la política pide 2; falta la de APV-TA-01 | — | Lúcia Pereira | — | `20-vacantes/registro-vagas.xlsx` fila 3 |
| 11 | Una vacante se cubrió en el periodo después del plazo de cobertura de la política (`vacancy_filled_late`) | VAC-05 · PC-03: abierta el 2026-09-15 y cubierta el 2026-11-12, a los 58 días; la política da 45 | — | André Moraes | 13 | `20-vacantes/registro-vagas.xlsx` fila 6 |
| 12 | Llegó un dato que no se debe tratar —fotografía, edad, documento de identidad, salud—, y se excluye del análisis (`protected_data_received`) | CAN-C02: llegó fotografia; se excluye del análisis y no se usa para nada | — | — | — | `30-candidatos/VAC-01/CAN-C02/foto.jpg` · `30-candidatos/VAC-01/CAN-C02/hoja-de-vida.pdf` |
| 13 | Llegó un dato que no se debe tratar —fotografía, edad, documento de identidad, salud—, y se excluye del análisis (`protected_data_received`) | CAN-C06: llegó fecha de nacimiento; se excluye del análisis y no se usa para nada | — | — | — | `30-candidatos/VAC-01/CAN-C06/hoja-de-vida.pdf` |
| 14 | Llegó un dato que no se debe tratar —fotografía, edad, documento de identidad, salud—, y se excluye del análisis (`protected_data_received`) | CAN-C06: llegó fotografia; se excluye del análisis y no se usa para nada | — | — | — | `30-candidatos/VAC-01/CAN-C06/foto.jpg` · `30-candidatos/VAC-01/CAN-C06/hoja-de-vida.pdf` |
| 15 | Un requisito esencial del perfil no tiene evidencia ni en la hoja de vida ni en sus soportes (`requirement_not_evidenced`) | CAN-C01: el requisito esencial R1 «Contabilidade conforme as IFRS» del perfil PC-01 no tiene evidencia ni en la hoja de vida ni en sus soportes | — | — | — | `30-candidatos/VAC-01/CAN-C01/hoja-de-vida.pdf` |
| 16 | Un requisito esencial del perfil no tiene evidencia ni en la hoja de vida ni en sus soportes (`requirement_not_evidenced`) | CAN-C08: el requisito esencial R1 «Finanças e análise de demonstrações financeiras» del perfil PC-04 no tiene evidencia ni en la hoja de vida ni en sus soportes | — | — | — | `30-candidatos/VAC-02/CAN-C08/hoja-de-vida.pdf` |
| 17 | Un requisito esencial del perfil no tiene evidencia ni en la hoja de vida ni en sus soportes (`requirement_not_evidenced`) | CAN-C08: el requisito esencial R3 «Critério e tomada de decisão de crédito» del perfil PC-04 no tiene evidencia ni en la hoja de vida ni en sus soportes | — | — | — | `30-candidatos/VAC-02/CAN-C08/hoja-de-vida.pdf` |

## El resultado

**En la ficha:** 11 candidatos · **Vacantes en el registro:** 5 · **Perfiles de Norma:** 6 (periodo 2026-11).

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `20-vacantes/registro-vagas.xlsx`
- `30-candidatos/VAC-01/CAN-C01/hoja-de-vida.pdf`
- `30-candidatos/VAC-01/CAN-C02/foto.jpg`
- `30-candidatos/VAC-01/CAN-C02/hoja-de-vida.pdf`
- `30-candidatos/VAC-01/CAN-C03/certificado-laboral.pdf`
- `30-candidatos/VAC-01/CAN-C03/hoja-de-vida.pdf`
- `30-candidatos/VAC-01/CAN-C04/hoja-de-vida.pdf`
- `30-candidatos/VAC-01/CAN-C06/foto.jpg`
- `30-candidatos/VAC-01/CAN-C06/hoja-de-vida.pdf`
- `30-candidatos/VAC-01/CAN-C10/tarjeta-profesional.pdf`
- `30-candidatos/VAC-01/CAN-C11/hoja-de-vida.pdf`
- `30-candidatos/VAC-02/CAN-C07/hoja-de-vida.pdf`
- `30-candidatos/VAC-02/CAN-C08/hoja-de-vida.pdf`
- `30-candidatos/VAC-03/CAN-C09/hoja-de-vida.pdf`
- `40-autorizaciones/registro-autorizacoes.csv`
- `50-ats/exportacao-ats-gupy.csv`

---

La corrida quedó registrada como `2026-11-16-talent-scan-1`, con 17 hallazgos. Lo que se mostró está en `estado-talento/23456789000155-banco-bandeirante-sintetico/corridas/salida-talent-scan.md`.