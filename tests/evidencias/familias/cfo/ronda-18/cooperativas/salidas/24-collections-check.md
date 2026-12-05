# /criterio-treasury:collections-check 

Los términos (versión 1.6) están vigentes y ya figuran aceptados, así que no hizo falta registrar la aceptación de nuevo. Corrí el reporte de recaudo y cartera de septiembre de 2026 (periodo 2026-09) para Cooperativa Sierra Alta, con fecha de prueba 2026-10-06.

## Lo que hay que atender

1. **Pago aplicado de más:** el pago R-01 por 1,200.00 está aplicado por 2,400.00. Está en `recaudos.csv` fila 2 y en `aplicacion.csv` filas 2 y 6.
2. **Factura vencida sin gestión:** la factura F-24 del cliente 23003 lleva 61 días vencida por 300.00 y no tiene gestión de cobro registrada. Pasó los días de mora de la política (`cartera.csv` fila 5, `politica-tesoreria.csv` fila 8).

## Resultado

- **Recaudo:** 4 pagos por 3,050.00 y aplicado 4,250.00. Hay 0 pagos sin aplicar, 1 aplicado de más y 0 aplicados a otro tercero.
- **Cartera:** 4 documentos de 3 clientes por 2,150.00. Por edades:

| Al día | 1–30 | 31–60 | 61–90 | Más de 90 |
|---|---|---|---|---|
| 400.00 | 850.00 | 600.00 | 300.00 | 0.00 |

- **Gestión de cobranza:** 2 gestiones, con 0 fuera de horario, 0 semanas sobre el límite y 0 promesas incumplidas.
- **No se pudo procesar:** falta el extracto de `2026-09/20-bancos/pacifico-2302`.
- El agente no hizo preguntas en esta corrida.

La corrida quedó registrada como `2026-10-06-collections-check-1` con 5 hallazgos. Lo mostrado está en `estado-finanzas/1790012345001-cooperativa-sierra-alta/corridas/salida-collections-check.md`. El motor guardó el reporte en `estado-finanzas/1790012345001-cooperativa-sierra-alta/tesoreria/2026-09/reporte-collections-check.md`; no abrí ese archivo.