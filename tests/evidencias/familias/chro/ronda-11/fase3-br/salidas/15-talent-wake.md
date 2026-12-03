# /criterio-talent:talent-wake 

Hoy solo tocaba talent-scan, y en Rostrum no había peticiones abiertas. Los términos siguen vigentes (aceptados por José Francisco Ñáñez el 2026-10-15).

Desde la corrida anterior no hay documentos nuevos, cambiados ni borrados, así que ninguna hoja de vida se agregó a la ficha. Las señales se recalcularon sobre la ficha que ya existía para el periodo 2026-09.

La carpeta tiene nombres en portugués (00-marco, 10-perfis, 20-vagas) y el inventario los marca como fuera de la estructura. El reporte cita los archivos en la ubicación donde están.

# Qué cambió en la selección · Banco do Brasil Sul (sintetizado) · periodo 2026-09

**Entidad:** Banco do Brasil Sul (sintetizado) (00000000000272) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Cándido, versión 1.6.0 · **Comando:** `talent-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | No hay autorización de tratamiento de datos del candidato, o es posterior a recibir sus datos (`consent_missing`) | CND-032: no está en el registro de autorizaciones de tratamiento de datos | — | — | — | `30-candidatos/VG-12/CND-032.pdf` |
| 2 | La hoja de vida afirma un título, una certificación o un empleo sin el documento que lo soporte (`claim_without_support`) | CND-031: el título «Bacharelado em Ciência da Computação (concluído em 2019)» no tiene el documento que lo soporte | — | — | — | `30-candidatos/VG-12/CND-031.pdf` |
| 3 | La hoja de vida afirma un título, una certificación o un empleo sin el documento que lo soporte (`claim_without_support`) | CND-031: el empleo «Desenvolvedor Backend Sênior na Fintech Modelo Ltda» no tiene el documento que lo soporte | — | — | — | `30-candidatos/VG-12/CND-031.pdf` |
| 4 | La hoja de vida afirma un título, una certificación o un empleo sin el documento que lo soporte (`claim_without_support`) | CND-031: la certificación «AWS Certified Solutions Architect Associate» no tiene el documento que lo soporte | — | — | — | `30-candidatos/VG-12/CND-031.pdf` |
| 5 | La hoja de vida afirma un título, una certificación o un empleo sin el documento que lo soporte (`claim_without_support`) | CND-032: el título «Tecnólogo em Análise de Sistemas (concluído em 2023)» no tiene el documento que lo soporte | — | — | — | `30-candidatos/VG-12/CND-032.pdf` |
| 6 | La hoja de vida afirma un título, una certificación o un empleo sin el documento que lo soporte (`claim_without_support`) | CND-032: el empleo «Desenvolvedora Júnior» no tiene el documento que lo soporte | — | — | — | `30-candidatos/VG-12/CND-032.pdf` |
| 7 | La hoja de vida afirma un título, una certificación o un empleo sin el documento que lo soporte (`claim_without_support`) | CND-041: el título «Bacharelado em Economia (2018)» no tiene el documento que lo soporte | — | — | — | `30-candidatos/VG-15/CND-041.pdf` |
| 8 | La hoja de vida afirma un título, una certificación o un empleo sin el documento que lo soporte (`claim_without_support`) | CND-041: el empleo «Analista de Crédito Corporativo no Banco Alfa Sintético» no tiene el documento que lo soporte | — | — | — | `30-candidatos/VG-15/CND-041.pdf` |
| 9 | Una vacante se cubrió en el periodo después del plazo de cobertura de la política (`vacancy_filled_late`) | VG-12 · perfil_analista-sistemas.docx: abierta el 2026-07-01 y cubierta el 2026-08-25, a los 55 días; la política da 45 | — | — | 10 | `20-vagas/vagas_2026-09-30.xlsx` fila 2 |

## El resultado

**En la ficha:** 3 candidatos · **Vacantes en el registro:** 2 · **Perfiles de Norma:** 2 (periodo 2026-09).

## Lo que no se pudo procesar

- `20-vagas/vagas_2026-09-30.xlsx`: fila 2: el perfil perfil_analista-sistemas.docx de la vacante VG-12 no está entre los que procesó Norma
- `20-vagas/vagas_2026-09-30.xlsx`: fila 3: el perfil perfil_analista-credito.docx de la vacante VG-15 no está entre los que procesó Norma
- `20-vacantes`: la vacante VG-12 no tiene un perfil procesado por Norma: sus candidatos no se contrastan requisito por requisito
- `20-vacantes`: la vacante VG-15 no tiene un perfil procesado por Norma: sus candidatos no se contrastan requisito por requisito

## Las preguntas que hizo

- ¿La entidad, su identificación fiscal y el país? → Banco do Brasil Sul (sintetizado), 00000000000272 (sintética: la exportación no la trae), BR, BRL; los mismos que ya fijó el setup de Norma.
- ¿El periodo? → 2026-09, el último mes del trimestre cerrado (2026-07 a 2026-09); las vacantes cubiertas tarde se revisan en los tres meses (filled_window_months 3).
- ¿El plazo de cobertura de una vacante? → 45 días corridos desde la apertura: 00-marco/politica-selecao_2026-09-30.docx, punto 1.
- ¿Los días de conservación de los datos de un candidato? → 180 días corridos: 00-marco/politica-selecao_2026-09-30.docx, punto 2.
- ¿Cuántas aprobaciones y de quién para abrir una vacante? → La política dice «Diretor da área solicitante» (punto 3), sin código de persona ni número: approvals_required y required_approvers quedan vacíos y no se revisa.
- ¿El estándar? → CBO, 00-marco/CBO2002_Ocupacoes_Oficial.csv, el mismo que usa Norma.
- ¿Los reportes de candidatos se publican en Rostrum? → No (selection.publish false).
- ¿Dónde se guarda el estado? → estado-talento/00000000000272-banco-do-brasil-sul-sintetizado.
- ¿Se deja la marca _CRITERIO_TALENTO.txt en la carpeta? → Sin un sí explícito, no se marca.
- ¿Dónde están los soportes que la hoja de vida dice anexados? → Cada carpeta de vacante trae solo un PDF por candidato; los diplomas, declaraciones y certificados que la hoja de vida dice anexados no llegaron como archivo: support va null y la evidencia se cita en la hoja de vida.

## Fuentes

- `20-vagas/vagas_2026-09-30.xlsx`
- `30-candidatos/VG-12/CND-031.pdf`
- `30-candidatos/VG-12/CND-032.pdf`
- `30-candidatos/VG-15/CND-041.pdf`

---

Las dos corridas quedaron registradas, cada una con lo que se mostró: `2026-10-15-talent-scan-2` y `2026-10-15-talent-wake-1`, ambas con el caso 2026-09.