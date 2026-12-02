# /criterio-legal:legal-setup legal/3101845126-hospital-metropolitano-de-la-meseta-sint

Soy Fidel. Proceso lo que tu empresa firmó y te digo qué vence, quién firmó con qué facultad y qué se pagó por fuera de lo pactado.

**La carpeta:** encontré solo una, `legal/3101845126-hospital-metropolitano-de-la-meseta-sint`, y la tomé. Tiene `00-referencia/`, `10-registro/`, `20-politicas/`, `30-normativa/` y `40-canal/`, 6 contratos y 3 periodos de cumplimiento.

**Lo que hay en la carpeta:**
- 6 contratos en `contratos/`, del CTR-4901 al CTR-4906.
- Están el registro de contratos, la exportación de pagos y la matriz de atribuciones.
- No hay nada fuera de la estructura recomendada.

**Las respuestas a las preguntas, sacadas de los documentos:**
1. **Entidad:** Hospital Metropolitano de la Meseta Sintético, cédula jurídica 3101845126, Costa Rica, en colones (CRC).
2. **Matriz de atribuciones:** está en `00-referencia/matriz-atribuciones.csv`, así que el chequeo de facultades se puede hacer.
3. **Avisos:** 60 días antes de un vencimiento y 30 antes de un preaviso.
4. **Certificado de la contraparte:** como máximo 30 días de antigüedad al firmar.
5. **Entidad pública:** no. Ningún documento menciona SICOP ni la contratación pública, y la cédula 3-101 es de una sociedad anónima.
6. **Dónde guardo lo que encuentro:** en `estado-legal/3101845126-hospital-metropolitano-de-la-meseta-sint`, fuera de la carpeta de documentos.
7. **Términos (versión 1.6):** José Francisco Ñáñez los aceptó el 2026-10-06. Este es el texto que mostré:

> Criterio entrega a la dirección análisis contrastado contra la evidencia: cada cifra, cada señal y cada vencimiento con la cita del documento del que sale. No sustituye el juicio de quien decide ni la asesoría profesional: la decisión, y su verificación, son de quien la firma. Procesa los documentos que usted le indique y dice lo que muestran; lo que se acordó fuera de ellos no lo conoce. Lo ejecuta un modelo de lenguaje (LLM), que puede equivocarse, y por eso ningún dato llega sin su fuente. Sus documentos se procesan en la infraestructura de la plataforma de IA donde lo ejecuta, no solo en su equipo. Cada versión se prueba antes de publicarse y su evidencia es pública; la garantía y la responsabilidad son las de la licencia Apache 2.0. Se acepta una vez y deja un comprobante en Markdown y PDF con su huella SHA-256; actualizar no pide aceptar de nuevo, salvo que estos términos cambien. Términos completos y nota legal: https://www.josenanez.com/es/agents/criterio-pmo/legal

El comprobante quedó en `.criterio/terminos/aceptacion-criterio-legal-1.9.1-2026-10-06.md` y en `.pdf`. Dejé la marca `_CRITERIO_LEGAL.txt` en la carpeta de la entidad; es lo único que escribí dentro de los documentos. La configuración está en `.criterio/legal/3101845126/config.json` y pasó la validación sin problemas.

**Las fichas:** procesé los 6 contratos con sus pólizas y certificados, el otrosí OT-1 del CTR-4902 y el acta del comité del CTR-4905. Las fichas no tienen campos con problemas. El motor encontró 5 señales:
- una firma sin facultad;
- pagos por encima del valor pactado;
- un preaviso vencido;
- una obligación vencida sin evidencia;
- una garantía que falta.

El detalle de la firma, los pagos y la garantía no está en este calendario: lo dan `/criterio-legal:authority-check` y `/criterio-legal:contract-execution`.

---

# Vencimientos, preavisos y obligaciones · Hospital Metropolitano de la Meseta Sintético · al 2026-10-06

**Entidad:** Hospital Metropolitano de la Meseta Sintético (3101845126) · **Fecha de corte:** 2026-10-06 · **Procesado:** 2026-10-06 · **Agente:** Fidel, versión 1.9.1 · **Comando:** `obligations-calendar`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Pasó la fecha límite del preaviso de un contrato con renovación automática sin una decisión registrada (`renewal_notice_missed`) | CTR-4901: el preaviso venció el 2026-10-01 sin decisión; el contrato se prorroga en sus términos el 2026-10-31 | — | — | 5 | `contratos/CTR-4901-sistemas-de-historia-clinica-del-valle-s/10-contrato/contrato.md` |
| 2 | Una obligación del contrato pasó su fecha sin evidencia (`contract_obligation_overdue`) | CTR-4904 · OBL-1 · Informe mensual de ejecución (el de agosto): venció el 2026-09-05 y no hay evidencia en 40-ejecucion/ | — | Licencias de Imagenología Sintética S.A. | 31 | `contratos/CTR-4904-licencias-de-imagenologia-sintetica-s-a/10-contrato/contrato.md, cláusula 5` |

## El resultado

| Fecha | Contrato | Qué | Días | Evidencia |
|---|---|---|---|---|
| 2026-09-30 | CTR-4901 | obligación OBL-3 · Reporte de operaciones al oficial de cumplimiento | -6 | `contratos/CTR-4901-sistemas-de-historia-clinica-del-valle-s/40-ejecucion/OBL-3_reporte-de-operaciones-al-oficial-de-cum.md` |
| 2026-10-01 | CTR-4901 | límite del preaviso | -5 | — |
| 2026-10-31 | CTR-4901 | terminación | 25 | — |
| 2026-10-31 | CTR-4901 | obligación OBL-2 · Informe final y acta de liquidación | 25 | — |
| 2026-11-20 | CTR-4905 | terminación | 45 | — |
| 2026-11-20 | CTR-4905 | obligación OBL-2 · Informe final y acta de liquidación | 45 | — |
| 2026-12-31 | CTR-4903 | terminación | 86 | — |
| 2026-12-31 | CTR-4903 | obligación OBL-2 · Informe final y acta de liquidación | 86 | — |

Entre 30 días atrás y 90 adelante. La decisión de renovar o terminar es de una persona.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `contratos/CTR-4901-sistemas-de-historia-clinica-del-valle-s/10-contrato/contrato.md`
- `contratos/CTR-4904-licencias-de-imagenologia-sintetica-s-a/10-contrato/contrato.md, cláusula 5`

---

**Cuándo vuelvo:** sin reloj. La tarea programada necesita un sí explícito y en esta prueba nadie lo dio. Para correrlo a mano: `/criterio-legal:legal-wake`.

La corrida quedó registrada como `2026-10-06-legal-setup-1`, y lo que se mostró está en `estado-legal/3101845126-hospital-metropolitano-de-la-meseta-sint/corridas/salida-legal-setup.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.