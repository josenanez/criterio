# /criterio-talent:talent-setup talento/00000000000272-banco-do-brasil-sul-sintetizado

Soy Cándido. Pongo cada afirmación de una hoja de vida al lado de su soporte y cada candidato al lado del perfil. No doy puntajes ni decido sobre nadie.

Cándido quedó instalado sobre Banco do Brasil Sul (sintetizado). Hay dos problemas: el registro de vacantes nombra los perfiles de otra forma que Norma, y los soportes de las hojas de vida no llegaron como archivo. El primero impide revisar a los candidatos requisito por requisito.

**Carpeta:** `talento/00000000000272-banco-do-brasil-sul-sintetizado`, la que venía en el argumento. La búsqueda desde la sesión no la encontró por su cuenta.

**Lo que procesé (10 archivos).** La carpeta usa nombres en portugués y no sigue la estructura recomendada, pero el motor la reconoce tal como está. No moví ni renombré nada.
- **`00-marco/`** (iría en `00-referencia/`): la política `politica-selecao_2026-09-30.docx` y la CBO.
- **Registro de vacantes, `20-vagas/vagas_2026-09-30.xlsx`:** reconocí `vaga_id`, `perfil`, `data_abertura`, `data_fechamento` y `status`. `aprovador` y `data_aprovacao` no se usan como responsable.
- **Autorizaciones, `30-candidatos/autorizacoes_2026-09-30.xlsx`** (iría en `40-autorizaciones/`): `candidato_id`, `data_consentimento`, `finalidade` y `consentimento`.
- **Exportación del ATS, `30-candidatos/ats_2026-09-30.xlsx`** (iría en `50-ats/`): `candidato_id`, `vaga_id`, `data_candidatura`, `etapa_atual` y `data_etapa`.
- **Hojas de vida:** `VG-12/CND-031.pdf`, `VG-12/CND-032.pdf` y `VG-15/CND-041.pdf`.

**Respuestas, tomadas de los documentos y de lo que ya se fijó en la instalación de Norma:**
- **Entidad:** Banco do Brasil Sul (sintetizado), 00000000000272 (sintética), BR, BRL.
- **Periodo:** 2026-09, cierre del trimestre 2026-07 a 2026-09. Las vacantes cubiertas tarde se revisan en los tres meses.
- **Plazo para cubrir una vacante:** 45 días corridos desde la apertura (política, punto 1).
- **Conservación de los datos:** 180 días corridos (punto 2).
- **Aprobación para abrir una vacante:** la política dice «Diretor da área solicitante» (punto 3), sin número de aprobaciones ni código de persona. Por eso no se revisa.
- **Estándar de ocupaciones:** CBO.
- **Reportes de candidatos en Rostrum:** no. Las indicaciones decían a la vez «sí se publica en Rostrum» y «los reportes de candidatos no se publican»; para los reportes de candidatos apliqué la segunda.
- **Estado:** `estado-talento/00000000000272-banco-do-brasil-sul-sintetizado`.
- **Marca `_CRITERIO_TALENTO.txt`:** no la dejé, porque nadie dio un sí explícito.

**Términos.** Criterio entrega a la dirección análisis contrastado contra la evidencia: cada cifra, cada señal y cada vencimiento con la cita del documento del que sale. No sustituye el juicio de quien decide ni la asesoría profesional: la decisión, y su verificación, son de quien la firma. Procesa los documentos que usted le indique y dice lo que muestran; lo que se acordó fuera de ellos no lo conoce. Lo ejecuta un modelo de lenguaje (LLM), que puede equivocarse, y por eso ningún dato llega sin su fuente. Sus documentos se procesan en la infraestructura de la plataforma de IA donde lo ejecuta, no solo en su equipo. Cada versión se prueba antes de publicarse y su evidencia es pública; la garantía y la responsabilidad son las de la licencia Apache 2.0. Se acepta una vez y deja un comprobante en Markdown y PDF con su huella SHA-256; actualizar no pide aceptar de nuevo, salvo que estos términos cambien. Términos completos y nota legal: https://www.josenanez.com/es/agents/criterio-pmo/legal

José Francisco Ñáñez los aceptó el 2026-10-15 (términos 1.6). El comprobante quedó en `.criterio/terminos/aceptacion-criterio-talent-1.6.0-2026-10-15.md` y en su `.pdf`. La configuración quedó en `.criterio/seleccion/00000000000272/config.json`.

Antes del reporte, los dos problemas en detalle:
- **Los perfiles no emparejan.** El registro de vacantes nombra cada perfil por su archivo (`perfil_analista-sistemas.docx`), mientras que Norma lo registró como `analista-sistemas`. Mientras sigan así, el motor no puede poner a los candidatos al lado de su perfil.
- **Faltan los soportes.** Las hojas de vida dicen traer anexos (diploma, declaración, certificado), pero llegó un solo PDF por candidato. La evidencia se citó en la propia hoja de vida.

# Las vacantes contra su plazo · Banco do Brasil Sul (sintetizado) · periodo 2026-09

**Entidad:** Banco do Brasil Sul (sintetizado) (00000000000272) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Cándido, versión 1.6.0 · **Comando:** `vacancy-status`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una vacante se cubrió en el periodo después del plazo de cobertura de la política (`vacancy_filled_late`) | VG-12 · perfil_analista-sistemas.docx: abierta el 2026-07-01 y cubierta el 2026-08-25, a los 55 días; la política da 45 | — | — | 10 | `20-vagas/vagas_2026-09-30.xlsx` fila 2 |

## El resultado

| Vacante | Perfil | Apertura | Plazo | Tope | Cierre | Días | Responsable |
|---|---|---|---|---|---|---|---|
| VG-12 | perfil_analista-sistemas.docx | 2026-07-01 | 45 días | 2026-08-15 | 2026-08-25 | 55 | — |
| VG-15 | perfil_analista-credito.docx | 2026-08-10 | 45 días | 2026-09-24 | 2026-09-10 | 31 | — |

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

**Cuándo vuelvo:** sin reloj. La tarea programada necesita un sí explícito y en esta sesión no lo hubo. Para revisar a mano lo que toca: `/criterio-talent:talent-wake`.

La corrida quedó registrada como `2026-10-15-talent-setup-1`. Lo que se mostró aquí quedó en `estado-talento/00000000000272-banco-do-brasil-sul-sintetizado/corridas/salida-talent-setup.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.