# /criterio-risk-events:events-setup riesgos/96512378-4-energia-del-maule-sintetica

Mi resumen, antes del reporte: dos indicadores están en alerta sin una acción registrada y dos no reportaron valor en el periodo. El acta solo trae una acción, la de KRI-06, y la mención de KRI-01 no es una acción. Decidir qué se hace con cada uno le toca al comité de riesgos.

# Cada indicador contra su umbral · Energía del Maule Sintética · periodo 2026-10

**Entidad:** Energía del Maule Sintética (96512378-4) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Casandra, versión 1.3.0 · **Comando:** `kri-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un indicador clave está en su umbral de alerta o de límite y no tiene acción registrada (`kri_alert_without_action`) | KRI-01 · Conexiones ilegales detectadas por cada 10.000 usuarios: dio 52 en 2026-10, en su zona de alerta (40), y no hay una acción registrada en la tabla de acciones ni en un acta | — | Operaciones | — | `00-marco/indicadores_clave.xlsx` fila 2 · `20-indicadores/valores_indicadores_2026-10.xlsx` fila 2 |
| 2 | Un indicador clave está en su umbral de alerta o de límite y no tiene acción registrada (`kri_alert_without_action`) | KRI-12 · Reclamos por cada 10.000 usuarios: dio 19 en 2026-10, en su zona de alerta (15), y no hay una acción registrada en la tabla de acciones ni en un acta | — | Comunicaciones | — | `00-marco/indicadores_clave.xlsx` fila 7 · `20-indicadores/valores_indicadores_2026-10.xlsx` fila 6 |
| 3 | Un indicador clave no tiene valor en el periodo (`kri_not_reported`) | KRI-03 · Rotación del personal de operación: no tiene valor en 2026-10 | — | Gerencia comercial | — | `00-marco/indicadores_clave.xlsx` fila 4 |
| 4 | Un indicador clave no tiene valor en el periodo (`kri_not_reported`) | KRI-22 · Interrupciones del servicio por circuito: no tiene valor en 2026-10 | — | Comunicaciones | — | `00-marco/indicadores_clave.xlsx` fila 8 |

## El resultado

| Indicador | Sentido | Alerta | Límite | Valor del periodo | Zona | Acción |
|---|---|---|---|---|---|---|
| KRI-01 · Conexiones ilegales detectadas por cada 10.000 usuarios | mayor es peor | 40 | 60 | 52 | alerta | no |
| KRI-02 · Disponibilidad del sistema SCADA | menor es peor | 99.5 | 99 | 99.6 | normal | no |
| KRI-03 · Rotación del personal de operación | mayor es peor | 8 | 12 | — | sin valor | no |
| KRI-05 · Concentración de las ventas en los 20 mayores clientes | mayor es peor | 25 | 30 | 29 | alerta | sí |
| KRI-06 · Partidas sin conciliar a fin de mes | mayor es peor | 5 | 10 | 7 | alerta | sí |
| KRI-12 · Reclamos por cada 10.000 usuarios | mayor es peor | 15 | 25 | 19 | alerta | no |
| KRI-22 · Interrupciones del servicio por circuito | mayor es peor | 10 | 15 | — | sin valor | no |

Los umbrales los fija el marco de apetito de la organización.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-marco/indicadores_clave.xlsx`
- `20-indicadores/valores_indicadores_2026-10.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cro/FUENTES.es.md)

---

**El reloj:** como en esta sesión de prueba nadie puede dar el sí explícito que pide la tarea programada, no la creé. Para correrlo a mano: `/criterio-risk-events:events-wake`.

**Cuándo vuelvo:** sin reloj.

La configuración quedó en `.criterio/eventos/96512378-4/config.json`, el comprobante de los términos en `.criterio/terminos/aceptacion-criterio-risk-events-1.3.0-2026-11-25.md` (y su `.pdf`), y la corrida registrada como `2026-11-25-events-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.