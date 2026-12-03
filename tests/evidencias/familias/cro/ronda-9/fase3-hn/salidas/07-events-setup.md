# /criterio-risk-events:events-setup riesgos/9500000005-banco-de-honduras-sintetizado

Soy Casandra. Pongo cada indicador clave al lado de su umbral y cada evento de pérdida al lado de su registro y de la matriz; no califico riesgos ni cierro eventos.

**Carpeta:** 1. `riesgos/9500000005-banco-de-honduras-sintetizado`. Es la única candidata, ya estaba marcada con `_CRITERIO_RIESGOS.txt` y tiene las cinco carpetas esperadas, así que la tomo. Encontré 13 documentos, todos en su lugar.

**Respuestas que tomé de los documentos y de lo que me diste:**
- **Entidad:** Banco de Honduras (sintetizado), identificación fiscal 9500000005, Honduras, en HNL.
- **Periodo:** 2026-09, el trimestre cerrado.
- **Plazos:** salen de `00-marco/politica-riesgo-operacional_2026-09-30.docx`:
  - Un evento se registra en 5 días hábiles desde que se descubre.
  - Dos eventos cuentan como repetidos si caen dentro de 30 días calendario y comparten proceso, causa y categoría de Basilea.
  - Los feriados son 2026-09-15 y 2026-10-03. Todos los eventos de la base son de 2026.
- **Rostrum:** sí se publica.
- **Estado:** `estado-riesgos/9500000005-banco-de-honduras-sintetizado`.
- **Marca:** la carpeta ya la tenía, así que no la volví a poner.

**Términos (versión 1.6):** los acepta José Francisco Ñáñez el 2026-10-15. El comprobante quedó en `.criterio/terminos/aceptacion-criterio-risk-events-1.7.1-2026-10-15.md` y en el `.pdf` del mismo nombre.

**Configuración:** quedó en `.criterio/eventos/9500000005/config.json`.

**Ficha 2026-09:** procesé las dos actas.
- **Acta del 2026-09-30:** acuerda una acción sobre KRI-51, el despliegue de biometría conductual.
- **Acta del 2026-06-30:** no trae acciones sobre indicadores.

El motor también encontró un evento repetido y uno registrado tarde. No entran en este reporte: los muestran `/criterio-risk-events:pattern-check` y `/criterio-risk-events:event-check`.

# Cada indicador contra su umbral · Banco de Honduras (sintetizado) · periodo 2026-09

**Entidad:** Banco de Honduras (sintetizado) (9500000005) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Casandra, versión 1.7.1 · **Comando:** `kri-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un indicador clave está en su umbral de alerta o de límite y no tiene acción registrada (`kri_alert_without_action`) | KRI-52 · Minutos indisponibilidad pagos: dio 145 en 2026-09, en su zona de alerta (120), y no hay una acción registrada en la tabla de acciones ni en un acta | — | VP Operaciones | — | `00-marco/indicadores_2026-09-30.xlsx` fila 3 · `20-indicadores/valores_2026-09-30.xlsx` fila 6 |

## El resultado

| Indicador | Sentido | Alerta | Límite | Valor del periodo | Zona | Acción |
|---|---|---|---|---|---|---|
| KRI-51 · Monto fraude externo digital | mayor es peor | 2,375,000 | 3,000,000 | 3,700,000 | límite | sí |
| KRI-52 · Minutos indisponibilidad pagos | mayor es peor | 120 | 180 | 145 | alerta | no |
| KRI-53 · Tasa de reprocesos manuales | mayor es peor | 1.5 | 3 | 1.2 | normal | no |

Los umbrales los fija el marco de apetito de la organización.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-marco/indicadores_2026-09-30.xlsx`
- `20-indicadores/valores_2026-09-30.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cro/FUENTES.es.md)

**Cuándo vuelvo:** sin reloj. La tarea programada necesita un sí explícito y en esta sesión nadie lo dio. A mano se corre con `/criterio-risk-events:events-wake`.

La corrida quedó registrada como `2026-10-15-events-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.