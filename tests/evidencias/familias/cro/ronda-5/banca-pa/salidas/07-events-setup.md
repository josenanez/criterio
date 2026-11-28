# /criterio-risk-events:events-setup riesgos/155676543-2-2014-banco-bahia-de-panama-sintetico

Casandra quedó lista sobre Banco Bahía de Panamá Sintético. El primer reporte del periodo 2026-10 marca dos indicadores en alerta sin acción, KRI-01 y KRI-12, y dos sin valor, KRI-03 y KRI-22.

Soy Casandra. Pongo cada indicador clave al lado de su umbral y cada evento de pérdida al lado de su registro y de la matriz; no califico riesgos ni cierro eventos.

**La carpeta:** encontré una sola, `riesgos/155676543-2-2014-banco-bahia-de-panama-sintetico`. Ya estaba marcada con `_CRITERIO_RIESGOS.txt` y tiene las cinco carpetas de la estructura. Tiene 11 documentos, ninguno fuera de lugar ni ilegible.

**Lo que ya había respondido el setup de Severo (tomé lo que sugieren los documentos):**
- **Entidad:** Banco Bahía de Panamá Sintético, identificación fiscal 155676543-2-2014, Panamá (PA), USD.
- **Último periodo cerrado:** 2026-10, el de `20-indicadores/valores_indicadores_2026-10.xlsx`.
- **Plazos de la política** (`00-marco/politica_de_riesgo_operacional.pdf`):
  - Un evento se registra dentro de 30 días calendario.
  - Dos eventos del mismo tipo en el mismo proceso dentro de 12 meses cuentan como repetidos.
- **Publicar en Rostrum:** sí, porque el marco no dice otra cosa.
- **Dónde guardo lo que encuentro:** `estado-riesgos/155676543-2-2014-banco-bahia-de-panama-sintetico`.
- **Marca de la carpeta:** ya estaba, así que no la volví a dejar.

**Términos (versión 1.6):**

> Criterio entrega a la dirección análisis contrastado contra la evidencia: cada cifra, cada señal y cada vencimiento con la cita del documento del que sale. No sustituye el juicio de quien decide ni la asesoría profesional: la decisión, y su verificación, son de quien la firma. Procesa los documentos que usted le indique y dice lo que muestran; lo que se acordó fuera de ellos no lo conoce. Lo ejecuta un modelo de lenguaje (LLM), que puede equivocarse, y por eso ningún dato llega sin su fuente. Sus documentos se procesan en la infraestructura de la plataforma de IA donde lo ejecuta, no solo en su equipo. Cada versión se prueba antes de publicarse y su evidencia es pública; la garantía y la responsabilidad son las de la licencia Apache 2.0. Se acepta una vez y deja un comprobante en Markdown y PDF con su huella SHA-256; actualizar no pide aceptar de nuevo, salvo que estos términos cambien. Términos completos y nota legal: https://www.josenanez.com/es/agents/criterio-pmo/legal

José Francisco Ñáñez los aceptó el 2026-11-25. El comprobante quedó en `.criterio/terminos/aceptacion-criterio-risk-events-1.2.0-2026-11-25.md` y su `.pdf`.

**Configuración:** quedó en `.criterio/eventos/155676543-2-2014/config.json` y el motor la validó sin problemas.

**La primera ficha:** procesé el acta del comité de octubre y llevé a la ficha una acción: para KRI-06, la conciliación diaria automática de las cuentas puente. Sobre KRI-01 el acta solo dice «se revisará en la próxima sesión»; eso no es una acción acordada y no la registré.

# Cada indicador contra su umbral · Banco Bahía de Panamá Sintético · periodo 2026-10

**Entidad:** Banco Bahía de Panamá Sintético (155676543-2-2014) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Casandra, versión 1.2.0 · **Comando:** `kri-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un indicador clave está en su umbral de alerta o de límite y no tiene acción registrada (`kri_alert_without_action`) | KRI-01 · Transacciones fraudulentas por millón: dio 52 en 2026-10, en su zona de alerta (40), y no hay una acción registrada en la tabla de acciones ni en un acta | — | Operaciones | — | `00-marco/indicadores_clave.xlsx` fila 2 · `20-indicadores/valores_indicadores_2026-10.xlsx` fila 2 |
| 2 | Un indicador clave está en su umbral de alerta o de límite y no tiene acción registrada (`kri_alert_without_action`) | KRI-12 · Reclamos por cada 10.000 clientes: dio 19 en 2026-10, en su zona de alerta (15), y no hay una acción registrada en la tabla de acciones ni en un acta | — | Mercadeo | — | `00-marco/indicadores_clave.xlsx` fila 7 · `20-indicadores/valores_indicadores_2026-10.xlsx` fila 6 |
| 3 | Un indicador clave no tiene valor en el periodo (`kri_not_reported`) | KRI-03 · Rotación del personal de crédito: no tiene valor en 2026-10 | — | Vicepresidencia de crédito | — | `00-marco/indicadores_clave.xlsx` fila 4 |
| 4 | Un indicador clave no tiene valor en el periodo (`kri_not_reported`) | KRI-22 · Cancelaciones de productos en el primer mes: no tiene valor en 2026-10 | — | Mercadeo | — | `00-marco/indicadores_clave.xlsx` fila 8 |

## El resultado

| Indicador | Sentido | Alerta | Límite | Valor del periodo | Zona | Acción |
|---|---|---|---|---|---|---|
| KRI-01 · Transacciones fraudulentas por millón | mayor es peor | 40 | 60 | 52 | alerta | no |
| KRI-02 · Disponibilidad de los canales digitales | menor es peor | 99.5 | 99 | 99.6 | normal | no |
| KRI-03 · Rotación del personal de crédito | mayor es peor | 8 | 12 | — | sin valor | no |
| KRI-05 · Concentración de los depósitos en los 20 mayores | mayor es peor | 25 | 30 | 29 | alerta | sí |
| KRI-06 · Partidas sin conciliar a fin de mes | mayor es peor | 5 | 10 | 7 | alerta | sí |
| KRI-12 · Reclamos por cada 10.000 clientes | mayor es peor | 15 | 25 | 19 | alerta | no |
| KRI-22 · Cancelaciones de productos en el primer mes | mayor es peor | 10 | 15 | — | sin valor | no |

Los umbrales los fija el marco de apetito de la organización.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-marco/indicadores_clave.xlsx`
- `20-indicadores/valores_indicadores_2026-10.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cro/FUENTES.es.md)

**El reloj:** no dejé ninguna tarea programada, porque crearla pide un sí explícito y en esta prueba nadie lo dio. A mano se corre con `/criterio-risk-events:events-wake`.

**Cuándo vuelvo:** sin reloj.

La corrida quedó registrada como `2026-11-25-events-setup-1`, y la salida, en `estado-riesgos/155676543-2-2014-banco-bahia-de-panama-sintetico/corridas/salida-events-setup.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.