# /criterio-risk-events:events-setup riesgos/9200000002-banco-de-guatemala-sintetizado

Soy Casandra. Pongo cada indicador clave al lado de su umbral y cada evento de pérdida al lado de su registro y de la matriz. No califico riesgos ni cierro eventos.

**Carpeta:** 1. `riesgos/9200000002-banco-de-guatemala-sintetizado`, con 00-marco/, 10-exposicion/, 20-indicadores/, 30-eventos/ y 40-actas/. Era la única candidata, así que la tomé (sí). Procesé 13 documentos; ninguno estaba fuera de lugar ni era ilegible.

**Respuestas (de los documentos o de la persona):**
- **Entidad:** Banco de Guatemala (sintetizado), identificación fiscal 9200000002 (sintética), GT, en GTQ.
- **Último periodo cerrado:** 2026-09. Los cortes son trimestrales.
- **Plazo de registro:** 5 días hábiles desde que se descubre el evento. Los feriados son 2026-06-30, 2026-08-15 y 2026-09-15 (`00-marco/politica-riesgo-operacional_2026-09-30.docx`, puntos 1 y 4). La Resolución JM-56-2011, art. 11, fija el mismo plazo.
- **Eventos repetidos:** ventana de 30 días calendario. Tienen que coincidir el proceso, la causa y la categoría de Basilea (la misma política, puntos 2 y 3).
- **Se publica en Rostrum:** sí.
- **Estado:** `estado-riesgos/9200000002-banco-de-guatemala-sintetizado`.
- **Marca `_CRITERIO_RIESGOS.txt` en la carpeta:** sí.

**Términos (versión 1.6):**

> Criterio entrega a la dirección análisis contrastado contra la evidencia: cada cifra, cada señal y cada vencimiento con la cita del documento del que sale. No sustituye el juicio de quien decide ni la asesoría profesional: la decisión, y su verificación, son de quien la firma. Procesa los documentos que usted le indique y dice lo que muestran; lo que se acordó fuera de ellos no lo conoce. Lo ejecuta un modelo de lenguaje (LLM), que puede equivocarse, y por eso ningún dato llega sin su fuente. Sus documentos se procesan en la infraestructura de la plataforma de IA donde lo ejecuta, no solo en su equipo. Cada versión se prueba antes de publicarse y su evidencia es pública; la garantía y la responsabilidad son las de la licencia Apache 2.0. Se acepta una vez y deja un comprobante en Markdown y PDF con su huella SHA-256; actualizar no pide aceptar de nuevo, salvo que estos términos cambien. Términos completos y nota legal: https://www.josenanez.com/es/agents/criterio-pmo/legal

José Francisco Ñáñez los aceptó el 2026-10-15.
- **Comprobante:** `.criterio/terminos/aceptacion-criterio-risk-events-1.7.1-2026-10-15.md`, con su `.pdf`.
- **Configuración:** `.criterio/eventos/9200000002/config.json`.
- **Marca:** quedó en la carpeta.

**Actas:** en `40-actas/acta-comite_2026-09-30.pdf` (punto 2) encontré una acción sobre KRI-21 y la llevé a la ficha de 2026-09. `acta-comite_2026-06-30.pdf` no trae acciones sobre indicadores.

En la base de eventos encontré además un evento registrado tarde y uno repetido. Para verlos en detalle, corre `/criterio-risk-events:event-check` y `/criterio-risk-events:pattern-check`.

# Cada indicador contra su umbral · Banco de Guatemala (sintetizado) · periodo 2026-09

**Entidad:** Banco de Guatemala (sintetizado) (9200000002) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Casandra, versión 1.7.1 · **Comando:** `kri-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un indicador clave está en su umbral de alerta o de límite y no tiene acción registrada (`kri_alert_without_action`) | KRI-22 · Minutos indisponibilidad pagos: dio 145 en 2026-09, en su zona de alerta (120), y no hay una acción registrada en la tabla de acciones ni en un acta | — | VP Operaciones | — | `00-marco/indicadores_2026-09-30.xlsx` fila 3 · `20-indicadores/valores_2026-09-30.xlsx` fila 6 |

## El resultado

| Indicador | Sentido | Alerta | Límite | Valor del periodo | Zona | Acción |
|---|---|---|---|---|---|---|
| KRI-21 · Monto fraude externo digital | mayor es peor | 950,000 | 1,200,000 | 1,480,000 | límite | sí |
| KRI-22 · Minutos indisponibilidad pagos | mayor es peor | 120 | 180 | 145 | alerta | no |
| KRI-23 · Tasa de reprocesos manuales | mayor es peor | 1.5 | 3 | 1.2 | normal | no |

Los umbrales los fija el marco de apetito de la organización.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-marco/indicadores_2026-09-30.xlsx`
- `20-indicadores/valores_2026-09-30.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cro/FUENTES.es.md)

**Cuándo vuelvo:** sin reloj. En esta sesión nadie dio un sí explícito a la tarea programada, así que no la creé. Se corre a mano con `/criterio-risk-events:events-wake`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.