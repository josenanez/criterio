# /criterio-risk-events:events-setup riesgos/900555934-petrolera-de-los-llanos-orientales-sintetica

Soy Casandra. Pongo cada indicador clave al lado de su umbral y cada evento de pérdida al lado de su registro y de la matriz; no califico riesgos ni cierro eventos.

Casandra quedó configurada para la Petrolera de los Llanos Orientales Sintética, con los términos aceptados. En el periodo 2026-10, KRI-01 y KRI-12 están en alerta sin una acción registrada, y KRI-03 y KRI-22 no reportaron valor.

**Carpeta:** 1. `riesgos/900555934-petrolera-de-los-llanos-orientales-sintetica`. Es la única candidata, ya está marcada con `_CRITERIO_RIESGOS.txt` y tiene las cinco subcarpetas esperadas, así que la tomé.

**Respuestas, tomadas de los documentos y de la configuración de Severo:**
- **Entidad:** Petrolera de los Llanos Orientales Sintética, NIT 900555934, Colombia (COP).
- **Último periodo cerrado:** 2026-10.
- **Días para registrar un evento:** 30 días calendario. Lo saqué de `00-marco/politica_de_riesgo_operacional.pdf`, así que no son días hábiles.
- **Ventana de repetición:** 12 meses, mismo tipo y mismo proceso, sin exigir la misma causa. También sale de la política.
- **Publicar en Rostrum:** sí, porque el marco no dice otra cosa.
- **Dónde guardo el estado:** `estado-riesgos/900555934-petrolera-de-los-llanos-orientales-sintetica`.
- **Marca de la carpeta:** ya la tenía, así que no la volví a pedir.

**Términos**, tal como los trae el motor:

> Criterio entrega a la dirección análisis contrastado contra la evidencia: cada cifra, cada señal y cada vencimiento con la cita del documento del que sale. No sustituye el juicio de quien decide ni la asesoría profesional: la decisión, y su verificación, son de quien la firma. Procesa los documentos que usted le indique y dice lo que muestran; lo que se acordó fuera de ellos no lo conoce. Lo ejecuta un modelo de lenguaje (LLM), que puede equivocarse, y por eso ningún dato llega sin su fuente. Sus documentos se procesan en la infraestructura de la plataforma de IA donde lo ejecuta, no solo en su equipo. Cada versión se prueba antes de publicarse y su evidencia es pública; la garantía y la responsabilidad son las de la licencia Apache 2.0. Se acepta una vez y deja un comprobante en Markdown y PDF con su huella SHA-256; actualizar no pide aceptar de nuevo, salvo que estos términos cambien. Términos completos y nota legal: https://www.josenanez.com/es/agents/criterio-pmo/legal

José Francisco Ñáñez los aceptó el 2026-11-25. El comprobante quedó en `.criterio/terminos/aceptacion-criterio-risk-events-1.5.0-2026-11-25.md` y en su versión `.pdf`.

**Configuración:** `.criterio/eventos/900555934/config.json`

**Primera ficha:** procesé `40-actas/acta_comite_riesgos_2026-10.pdf`.
- **KRI-06:** el comité acordó una acción: «El comité aprueba la conciliación diaria automática de las cuentas puente».
- **KRI-01:** el acta solo dice que subió y que se revisará en la próxima sesión. Eso no es una acción.

Lo que hacer con estos cuatro indicadores lo decide el comité de riesgos.

# Cada indicador contra su umbral · Petrolera de los Llanos Orientales Sintética · periodo 2026-10

**Entidad:** Petrolera de los Llanos Orientales Sintética (900555934) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Casandra, versión 1.5.0 · **Comando:** `kri-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un indicador clave está en su umbral de alerta o de límite y no tiene acción registrada (`kri_alert_without_action`) | KRI-01 · Válvulas ilícitas detectadas por cada 100 km de oleoducto: dio 52 en 2026-10, en su zona de alerta (40), y no hay una acción registrada en la tabla de acciones ni en un acta | — | Operaciones | — | `00-marco/indicadores_clave.xlsx` fila 2 · `20-indicadores/valores_indicadores_2026-10.xlsx` fila 2 |
| 2 | Un indicador clave está en su umbral de alerta o de límite y no tiene acción registrada (`kri_alert_without_action`) | KRI-12 · Bloqueos de las comunidades por mes: dio 19 en 2026-10, en su zona de alerta (15), y no hay una acción registrada en la tabla de acciones ni en un acta | — | Asuntos corporativos | — | `00-marco/indicadores_clave.xlsx` fila 7 · `20-indicadores/valores_indicadores_2026-10.xlsx` fila 6 |
| 3 | Un indicador clave no tiene valor en el periodo (`kri_not_reported`) | KRI-03 · Rotación del personal de operación de campo: no tiene valor en 2026-10 | — | Gerencia comercial | — | `00-marco/indicadores_clave.xlsx` fila 4 |
| 4 | Un indicador clave no tiene valor en el periodo (`kri_not_reported`) | KRI-22 · Producción diferida por pozo: no tiene valor en 2026-10 | — | Asuntos corporativos | — | `00-marco/indicadores_clave.xlsx` fila 8 |

## El resultado

| Indicador | Sentido | Alerta | Límite | Valor del periodo | Zona | Acción |
|---|---|---|---|---|---|---|
| KRI-01 · Válvulas ilícitas detectadas por cada 100 km de oleoducto | mayor es peor | 40 | 60 | 52 | alerta | no |
| KRI-02 · Disponibilidad del SCADA de producción | menor es peor | 99.5 | 99 | 99.6 | normal | no |
| KRI-03 · Rotación del personal de operación de campo | mayor es peor | 8 | 12 | — | sin valor | no |
| KRI-05 · Concentración de las ventas en los 5 mayores compradores | mayor es peor | 25 | 30 | 29 | alerta | sí |
| KRI-06 · Partidas sin conciliar a fin de mes | mayor es peor | 5 | 10 | 7 | alerta | sí |
| KRI-12 · Bloqueos de las comunidades por mes | mayor es peor | 15 | 25 | 19 | alerta | no |
| KRI-22 · Producción diferida por pozo | mayor es peor | 10 | 15 | — | sin valor | no |

Los umbrales los fija el marco de apetito de la organización.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-marco/indicadores_clave.xlsx`
- `20-indicadores/valores_indicadores_2026-10.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cro/FUENTES.es.md)

**Reloj:** no creé una tarea programada, porque la sesión no tenía a nadie presente para dar un sí explícito. Para correrlo a mano: `/criterio-risk-events:events-wake`.

**Cuándo vuelvo:** sin reloj.

La corrida quedó registrada como `2026-11-25-events-setup-1`. Lo que mostré quedó en `estado-riesgos/900555934-petrolera-de-los-llanos-orientales-sintetica/corridas/salida-events-setup.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.