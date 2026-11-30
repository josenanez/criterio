# /criterio-risk-events:kri-check 

Los siete indicadores clave de 2026-11 salieron sin valor, así que ninguno se pudo comparar con su umbral. Los términos de la versión 1.6 ya estaban vigentes, aceptados en 1.3.0, y no hizo falta registrar una aceptación nueva.

# Cada indicador contra su umbral · Energía del Maule Sintética · periodo 2026-11

**Entidad:** Energía del Maule Sintética (96512378-4) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Casandra, versión 1.3.0 · **Comando:** `kri-check`

## Lo que hay que atender

| # | Señal | Qué | Responsable | Cita |
|---|---|---|---|---|
| 1 | `kri_not_reported` | KRI-01 · Conexiones ilegales detectadas por cada 10.000 usuarios: no tiene valor en 2026-11 | Operaciones | `00-marco/indicadores_clave.xlsx` fila 2 |
| 2 | `kri_not_reported` | KRI-02 · Disponibilidad del sistema SCADA: no tiene valor en 2026-11 | Tecnología | fila 3 |
| 3 | `kri_not_reported` | KRI-03 · Rotación del personal de operación: no tiene valor en 2026-11 | Gerencia comercial | fila 4 |
| 4 | `kri_not_reported` | KRI-05 · Concentración de las ventas en los 20 mayores clientes: no tiene valor en 2026-11 | Tesorería | fila 5 |
| 5 | `kri_not_reported` | KRI-06 · Partidas sin conciliar a fin de mes: no tiene valor en 2026-11 | Tesorería | fila 6 |
| 6 | `kri_not_reported` | KRI-12 · Reclamos por cada 10.000 usuarios: no tiene valor en 2026-11 | Comunicaciones | fila 7 |
| 7 | `kri_not_reported` | KRI-22 · Interrupciones del servicio por circuito: no tiene valor en 2026-11 | Comunicaciones | fila 8 |

## El resultado

| Indicador | Sentido | Alerta | Límite | Valor del periodo | Zona | Acción |
|---|---|---|---|---|---|---|
| KRI-01 | mayor es peor | 40 | 60 | — | sin valor | no |
| KRI-02 | menor es peor | 99.5 | 99 | — | sin valor | no |
| KRI-03 | mayor es peor | 8 | 12 | — | sin valor | no |
| KRI-05 | mayor es peor | 25 | 30 | — | sin valor | no |
| KRI-06 | mayor es peor | 5 | 10 | — | sin valor | no |
| KRI-12 | mayor es peor | 15 | 25 | — | sin valor | no |
| KRI-22 | mayor es peor | 10 | 15 | — | sin valor | no |

Los umbrales los fija el marco de apetito de la organización. Todo lo que llegó se procesó, y el agente no hizo preguntas en esta corrida. La fuente fue `00-marco/indicadores_clave.xlsx`.

El reporte quedó en `estado-riesgos/96512378-4-energia-del-maule-sintetica/eventos/2026-11/reporte-kri-check.md`. Lo mostrado quedó en `…/corridas/salida-kri-check.md`, y el motor registró la corrida como `2026-11-25-kri-check-1`.

Dos puntos sobre el cierre:
- **Salida guardada:** la copié del reporte del motor sin las tres líneas de introducción. Aquí la mostré resumida, sin las columnas de monto y de días, que venían vacías.
- **Fecha:** pasé `--today 2026-11-25` al motor en cada llamada. El reloj del sistema marca 2026-11-30.