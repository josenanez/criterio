# /criterio-talent:cv-check 

Ninguna afirmación se da por falsa: el reporte dice cuáles no tienen soporte. Los diplomas, declaraciones y certificados que las hojas de vida dicen anexados no llegaron como archivo, y las dos vacantes no tienen perfil procesado por Norma.

# Las hojas de vida contra sus soportes · Banco do Brasil Sul (sintetizado) · periodo 2026-09

**Entidad:** Banco do Brasil Sul (sintetizado) (00000000000272) · **Fecha de corte:** 2026-10-15 · **Agente:** Cándido, versión 1.6.0 · **Comando:** `cv-check`

## Lo que hay que atender

| # | Señal | Qué | Cita |
|---|---|---|---|
| 1 | `claim_without_support` | CND-031: el título «Bacharelado em Ciência da Computação (concluído em 2019)» no tiene el documento que lo soporte | `30-candidatos/VG-12/CND-031.pdf` |
| 2 | `claim_without_support` | CND-031: el empleo «Desenvolvedor Backend Sênior na Fintech Modelo Ltda» no tiene el documento que lo soporte | `30-candidatos/VG-12/CND-031.pdf` |
| 3 | `claim_without_support` | CND-031: la certificación «AWS Certified Solutions Architect Associate» no tiene el documento que lo soporte | `30-candidatos/VG-12/CND-031.pdf` |
| 4 | `claim_without_support` | CND-032: el título «Tecnólogo em Análise de Sistemas (concluído em 2023)» no tiene el documento que lo soporte | `30-candidatos/VG-12/CND-032.pdf` |
| 5 | `claim_without_support` | CND-032: el empleo «Desenvolvedora Júnior» no tiene el documento que lo soporte | `30-candidatos/VG-12/CND-032.pdf` |
| 6 | `claim_without_support` | CND-041: el título «Bacharelado em Economia (2018)» no tiene el documento que lo soporte | `30-candidatos/VG-15/CND-041.pdf` |
| 7 | `claim_without_support` | CND-041: el empleo «Analista de Crédito Corporativo no Banco Alfa Sintético» no tiene el documento que lo soporte | `30-candidatos/VG-15/CND-041.pdf` |

## El resultado

| Candidato | Vacante | Afirmaciones |
|---|---|---|
| CND-031 | VG-12 | 3 |
| CND-032 | VG-12 | 2 |
| CND-041 | VG-15 | 2 |

## Lo que no se pudo procesar

- `20-vagas/vagas_2026-09-30.xlsx`: el perfil perfil_analista-sistemas.docx de VG-12 y el perfil_analista-credito.docx de VG-15 no están entre los que procesó Norma.
- Las vacantes VG-12 y VG-15 no tienen perfil procesado por Norma: sus candidatos no se contrastan requisito por requisito.

## Las preguntas que hizo

Las del setup (entidad, periodo, plazo de 45 días, conservación de 180 días, estándar CBO, sin publicar) con su documento fuente. Los soportes que las hojas de vida dicen anexados no llegaron como archivo; la evidencia se cita en la hoja de vida.

## Fuentes

`30-candidatos/VG-12/CND-031.pdf`, `30-candidatos/VG-12/CND-032.pdf`, `30-candidatos/VG-15/CND-041.pdf`

---

La versión completa del reporte, tal como la escribió el motor, está en `estado-talento/00000000000272-banco-do-brasil-sul-sintetizado/seleccion/2026-09/reporte-cv-check.md`.

Resumí algunas secciones aquí; en el archivo `corridas/salida-cv-check.md` la salida quedó con el reporte completo del motor. La corrida quedó registrada como `2026-10-15-cv-check-1`, con 9 hallazgos.

Los términos ya estaban vigentes (versión 1.6, aceptados por José Francisco Ñáñez el 2026-10-15), así que no hubo nada que registrar.