# /criterio-risk-events:rcsa-check 

# La autoevaluación · Banco Mesoamericano Sintético · periodo 2026-11

Los términos v1.6 estaban vigentes, aceptados por José Francisco Ñáñez el 2026-11-25. El reporte es el del motor, sin cambios.

**Entidad:** Banco Mesoamericano Sintético (BMS0907153R2) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Casandra, versión 1.9.0 · **Comando:** `rcsa-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un riesgo con eventos de pérdida no está en la autoevaluación (`rcsa_risk_unassessed`) | R-04: tuvo 1 evento de pérdida y la autoevaluación no lo evalúa | 31,000,000.00 | — | — |  |
| 2 | Un control calificado efectivo tuvo eventos de pérdida después (`rcsa_effective_despite_losses`) | R-02 · Conciliación de la liquidación: calificado Efectivo el 2026-06-30, y el riesgo tuvo 1 evento de pérdida después (EV-03) | 4,300,000.00 | — | — | `60-autoevaluacion/rcsa.xlsx` fila 3 |

## El resultado

| Riesgo | Control | Calificación | Fecha | Eventos después |
|---|---|---|---|---|
| R-01 | Doble validación del desembolso | Efectivo | 2026-09-30 | — |
| R-02 | Conciliación de la liquidación | Efectivo | 2026-06-30 | EV-03 |
| R-03 | Monitoreo transaccional de canales | Requiere mejora | 2026-06-30 | EV-02, EV-12, EV-322 |
| R-05 | Revisión jurídica de las piezas | Requiere mejora | 2026-06-30 | — |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `60-autoevaluacion/rcsa.xlsx`

La corrida quedó registrada como `2026-11-25-rcsa-check-1`.