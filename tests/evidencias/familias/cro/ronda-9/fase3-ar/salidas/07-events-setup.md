# /criterio-risk-events:events-setup riesgos/9100000001-banco-de-argentina-sintetizado

Soy Casandra. Pongo cada indicador clave al lado de su umbral y cada evento de pérdida al lado de su registro y de la matriz; no califico riesgos ni cierro eventos.

**Carpeta.** Solo encontré una: `riesgos/9100000001-banco-de-argentina-sintetizado`, que tiene 00-marco/, 10-exposicion/, 20-indicadores/, 30-eventos/ y 40-actas/. Trabajé sobre ella. Tiene 13 documentos y todos están en su sitio.

**Respuestas.** Severo ya había fijado la carpeta, la entidad y dónde se guarda el estado; los usé tal cual.
- **Entidad:** Banco de Argentina (sintetizado), 9100000001 (sintética), en ARS.
- **País:** **GT**, como respondiste. ⚠️ Los documentos y la configuración de Severo dicen Argentina (AR): la política de riesgo operacional, la normativa (`normativa-riesgos_argentina`) y los feriados. Lo dejé en GT; confírmalo o corrígelo. Los feriados vienen de la política, así que los plazos no cambian.
- **Periodo:** 2026-09, el trimestre cerrado.
- **Plazos** (`00-marco/politica-riesgo-operacional_2026-09-30.docx`):
  - Un evento se registra en 5 días hábiles desde que se descubre (punto 1).
  - Dos eventos cuentan como repetidos si caen dentro de 30 días calendario (punto 2) y comparten proceso, causa y categoría (punto 3).
  - Feriados: 2026-07-09, 2026-08-17 y 2026-10-12 (punto 4).
- **Rostrum:** sí se publica.
- **Estado:** `estado-riesgos/9100000001-banco-de-argentina-sintetizado`.
- **Marca `_CRITERIO_RIESGOS.txt`:** nadie la autorizó, así que no la dejé.

**Términos (versión 1.6):**

> Criterio entrega a la dirección análisis contrastado contra la evidencia: cada cifra, cada señal y cada vencimiento con la cita del documento del que sale. No sustituye el juicio de quien decide ni la asesoría profesional: la decisión, y su verificación, son de quien la firma. Procesa los documentos que usted le indique y dice lo que muestran; lo que se acordó fuera de ellos no lo conoce. Lo ejecuta un modelo de lenguaje (LLM), que puede equivocarse, y por eso ningún dato llega sin su fuente. Sus documentos se procesan en la infraestructura de la plataforma de IA donde lo ejecuta, no solo en su equipo. Cada versión se prueba antes de publicarse y su evidencia es pública; la garantía y la responsabilidad son las de la licencia Apache 2.0. Se acepta una vez y deja un comprobante en Markdown y PDF con su huella SHA-256; actualizar no pide aceptar de nuevo, salvo que estos términos cambien. Términos completos y nota legal: https://www.josenanez.com/es/agents/criterio-pmo/legal

José Francisco Ñáñez los aceptó el 2026-10-15. El comprobante quedó en `.criterio/terminos/aceptacion-criterio-risk-events-1.8.0-2026-10-15.md` y en el `.pdf` del mismo nombre.

**Configuración:** quedó en `.criterio/eventos/9100000001/config.json` y la validación no encontró problemas.

**Actas.** Procesé las dos de `40-actas/`:
- La del 2026-09-30 acuerda una acción sobre KRI-11 (punto 2) y la llevé a la ficha del periodo.
- La del 2026-06-30 no trae ninguna acción sobre un indicador.

El cálculo del periodo también encontró un evento repetido y otro registrado tarde. Los muestran `/criterio-risk-events:event-check` y `/criterio-risk-events:pattern-check`.

# Cada indicador contra su umbral · Banco de Argentina (sintetizado) · periodo 2026-09

**Entidad:** Banco de Argentina (sintetizado) (9100000001) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Casandra, versión 1.8.0 · **Comando:** `kri-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un indicador clave está en su umbral de alerta o de límite y no tiene acción registrada (`kri_alert_without_action`) | KRI-12 · Minutos indisponibilidad pagos: dio 145 en 2026-09, en su zona de alerta (120), y no hay una acción registrada en la tabla de acciones ni en un acta | — | VP Operaciones | — | `00-marco/indicadores_2026-09-30.xlsx` fila 3 · `20-indicadores/valores_2026-09-30.xlsx` fila 6 |

## El resultado

| Indicador | Sentido | Alerta | Límite | Valor del periodo | Zona | Acción |
|---|---|---|---|---|---|---|
| KRI-11 · Monto fraude externo digital | mayor es peor | 95,000,000 | 120,000,000 | 148,000,000 | límite | sí |
| KRI-12 · Minutos indisponibilidad pagos | mayor es peor | 120 | 180 | 145 | alerta | no |
| KRI-13 · Tasa de reprocesos manuales | mayor es peor | 1.5 | 3 | 1.2 | normal | no |

Los umbrales los fija el marco de apetito de la organización.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-marco/indicadores_2026-09-30.xlsx`
- `20-indicadores/valores_2026-09-30.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cro/FUENTES.es.md)

**Cuándo vuelvo:** sin reloj, porque nadie dio un sí explícito a la tarea programada. Para correrlo a mano: `/criterio-risk-events:events-wake`.

La corrida quedó registrada como `2026-10-15-events-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.