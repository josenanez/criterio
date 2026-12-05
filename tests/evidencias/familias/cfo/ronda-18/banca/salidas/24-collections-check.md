# /criterio-treasury:collections-check 

Los términos (versión 1.6) ya estaban vigentes, así que no registré ninguna aceptación nueva. Corrí el reporte de Banco Andino (900123456) para el periodo 2026-09, con corte al 2026-09-30 y `--today 2026-10-06`. Tomé 2026-09 como periodo porque el argumento no traía uno.

# Recaudo y cartera · Banco Andino · periodo 2026-09

**Lo que hay que atender**

| # | Señal | Qué | Monto | Días | Cita |
|---|---|---|---|---|---|
| 1 | `payment_unidentified` | El pago R-05 del 2026-09-27 no está aplicado a ninguna factura. | 300.000,00 | — | `2026-09/60-tesoreria/recaudo/recaudos.csv` fila 6 |
| 2 | `promise_broken` | 11001 prometió pagar 2.400.000,00 el 2026-09-20 y pagó 0,00. | 2.400.000,00 | 16 | `2026-09/60-tesoreria/recaudo/gestiones.csv` fila 4 |

**El resultado**
- **Recaudo:** hay 5 pagos por 3.350.000,00. Están aplicados 3.050.000,00. Hay 1 pago sin aplicar, ninguno aplicado de más y ninguno aplicado a otro tercero.
- **Cartera:** son 3 documentos de 3 clientes por 1.850.000,00.

| Al día | 1–30 | 31–60 | 61–90 | Más de 90 |
|---|---|---|---|---|
| 400.000,00 | 850.000,00 | 600.000,00 | 0,00 | 0,00 |

- **Gestión de cobranza:** hay 3 gestiones, ninguna fuera de horario y ninguna semana sobre el límite. Hay 1 promesa incumplida.
- **No se pudo procesar:** nada. Todo lo que llegó se procesó.
- **Preguntas que hizo el motor:** ninguna en esta corrida.

**Fuentes:** `recaudos.csv` y `gestiones.csv`, en `2026-09/60-tesoreria/recaudo/`.

La salida quedó en `estado-finanzas/900123456-banco-andino/corridas/salida-collections-check.md`. El motor registró la corrida como `2026-10-06-collections-check-1`, con 5 hallazgos. El reporte del motor está en `tesoreria/2026-09/reporte-collections-check.md`.