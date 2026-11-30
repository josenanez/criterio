# /criterio-risk-events:events-wake 

Hoy tocaba el events-scan, por la revisión semanal. No llegaron documentos nuevos. Pasé a la ficha de 2026-11 la acción que el acta del comité acordó sobre KRI-06. Lo de KRI-01 no lo pasé, porque el acta solo dice que se revisará en la próxima sesión y eso no es una acción acordada. Ningún indicador está en alerta. Lo pendiente son indicadores sin valor en el periodo y eventos repetidos, registrados tarde, incompletos o fuera de la matriz. Todo eso lo decide el comité de riesgos.

# Qué cambió en los eventos · Energía del Maule Sintética · periodo 2026-11

**Entidad:** Energía del Maule Sintética (96512378-4) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Casandra, versión 1.3.0 · **Comando:** `events-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | El mismo tipo de evento se repite en el mismo proceso dentro de la ventana de la política (`loss_event_repeated`) | «Conexión ilegal» en Distribución: 2 eventos en los últimos 12 meses (EV-01, EV-02), del 2026-03-10 al 2026-08-02 | 40.600.000,00 | — | — | `30-eventos/base_de_eventos.xlsx` fila 2 · `30-eventos/base_de_eventos.xlsx` fila 3 |
| 2 | Un evento se registró después del plazo de la política desde que se descubrió (`loss_event_registered_late`) | EV-05 · Caída del sistema SCADA: se descubrió el 2026-07-01 y se registró el 2026-08-20; la política da 30 días | 31.000.000,00 | — | 20 | `30-eventos/base_de_eventos.xlsx` fila 6 |
| 3 | Un evento no corresponde a ningún riesgo de la matriz (`loss_event_risk_unmapped`) | EV-42 · Sanción por tratamiento de datos: el riesgo R-08 no está en la matriz | 12.000.000,00 | — | — | `30-eventos/base_de_eventos.xlsx` fila 14 · `00-marco/matriz_de_riesgos.xlsx` |
| 4 | Un evento no corresponde a ningún riesgo de la matriz (`loss_event_risk_unmapped`) | EV-04 · Multa ambiental: el riesgo R-09 no está en la matriz | 9.800.000,00 | — | — | `30-eventos/base_de_eventos.xlsx` fila 5 · `00-marco/matriz_de_riesgos.xlsx` |
| 5 | Un evento se registró después del plazo de la política desde que se descubrió (`loss_event_registered_late`) | EV-22 · Robo de cable en la red: se descubrió el 2026-06-10 y se registró el 2026-07-25; la política da 30 días | 7.400.000,00 | — | 15 | `30-eventos/base_de_eventos.xlsx` fila 11 |
| 6 | El mismo tipo de evento se repite en el mismo proceso dentro de la ventana de la política (`loss_event_repeated`) | «Faltante de repuestos en el almacén» en Subestaciones: 2 eventos en los últimos 12 meses (EV-321, EV-322), del 2026-04-10 al 2026-09-05 | 5.000.000,00 | — | — | `30-eventos/base_de_eventos.xlsx` fila 12 · `30-eventos/base_de_eventos.xlsx` fila 13 |
| 7 | Un indicador clave no tiene valor en el periodo (`kri_not_reported`) | KRI-01 · Conexiones ilegales detectadas por cada 10.000 usuarios: no tiene valor en 2026-11 | — | Operaciones | — | `00-marco/indicadores_clave.xlsx` fila 2 |
| 8 | Un indicador clave no tiene valor en el periodo (`kri_not_reported`) | KRI-02 · Disponibilidad del sistema SCADA: no tiene valor en 2026-11 | — | Tecnología | — | `00-marco/indicadores_clave.xlsx` fila 3 |
| 9 | Un indicador clave no tiene valor en el periodo (`kri_not_reported`) | KRI-03 · Rotación del personal de operación: no tiene valor en 2026-11 | — | Gerencia comercial | — | `00-marco/indicadores_clave.xlsx` fila 4 |
| 10 | Un indicador clave no tiene valor en el periodo (`kri_not_reported`) | KRI-05 · Concentración de las ventas en los 20 mayores clientes: no tiene valor en 2026-11 | — | Tesorería | — | `00-marco/indicadores_clave.xlsx` fila 5 |
| 11 | Un indicador clave no tiene valor en el periodo (`kri_not_reported`) | KRI-06 · Partidas sin conciliar a fin de mes: no tiene valor en 2026-11 | — | Tesorería | — | `00-marco/indicadores_clave.xlsx` fila 6 |
| 12 | Un indicador clave no tiene valor en el periodo (`kri_not_reported`) | KRI-12 · Reclamos por cada 10.000 usuarios: no tiene valor en 2026-11 | — | Comunicaciones | — | `00-marco/indicadores_clave.xlsx` fila 7 |
| 13 | Un indicador clave no tiene valor en el periodo (`kri_not_reported`) | KRI-22 · Interrupciones del servicio por circuito: no tiene valor en 2026-11 | — | Comunicaciones | — | `00-marco/indicadores_clave.xlsx` fila 8 |
| 14 | Un evento de pérdida no tiene causa, monto o proceso (`loss_event_incomplete`) | EV-03 · Error de facturación: la base no trae causa | 4.300.000,00 | — | — | `30-eventos/base_de_eventos.xlsx` fila 4 |
| 15 | Un evento de pérdida no tiene causa, monto o proceso (`loss_event_incomplete`) | EV-12 · Transformador averiado sin reporte: la base no trae monto | — | — | — | `30-eventos/base_de_eventos.xlsx` fila 10 |

## El resultado

**Indicadores clave de riesgo:** 7 · **En alerta o en su límite:** 0 · **Eventos en la base:** 13 · **Acciones tomadas de las actas:** 1.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-marco/indicadores_clave.xlsx`
- `00-marco/matriz_de_riesgos.xlsx`
- `30-eventos/base_de_eventos.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cro/FUENTES.es.md)

---

Las dos corridas quedaron registradas: `2026-11-25-events-scan-2` y `2026-11-25-events-wake-1`. Los términos ya estaban vigentes para esta versión, así que no hubo que registrar de nuevo la aceptación. No había peticiones abiertas en Rostrum.