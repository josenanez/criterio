# /criterio-treasury:collections-check 

Los términos (v1.6) están vigentes y quedaron aceptados por José Francisco Ñáñez el 2026-10-06. La configuración no trae cupos de crédito, días de mora ni límites de contacto en la política de tesorería. No los tomé de la ley ni los supuse, y alguien con autoridad sobre la política tiene que fijarlos. Por eso el reporte no evalúa cupos.

# Recaudo y cartera · Banco Andino · periodo 2026-09

**Entidad:** Banco Andino (900123456) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Áurea, versión 2.2.0 · **Aprueba:** Contralor · **Comando:** `collections-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un pago recibido no está aplicado a ninguna factura u obligación (`payment_unidentified`) | el pago R-05 del 2026-09-27 por 300.000,00 no está aplicado a ninguna factura | 300.000,00 | — | — | `2026-09/60-tesoreria/recaudo/recaudos.csv` fila 6 |
| 2 | Una promesa de pago venció y lo pagado no la cubre (`promise_broken`) | 11001 prometió pagar 2.400.000,00 el 2026-09-20 y pagó 0,00 | 2.400.000,00 | — | 16 | `2026-09/60-tesoreria/recaudo/gestiones.csv` fila 4 |

## El resultado

**Recaudo:** 5 pagos por 3.350.000,00 · aplicado 3.050.000,00 · sin aplicar 1 · aplicados de más 0 · a otro tercero 0

**Cartera:** 3 documentos de 3 clientes por 1.850.000,00

| Al día | 1–30 | 31–60 | 61–90 | Más de 90 |
|---|---|---|---|---|
| 400.000,00 | 850.000,00 | 600.000,00 | 0,00 | 0,00 |

**Gestión de cobranza:** 3 gestiones · fuera de horario 0 · semanas sobre el límite 0 · promesas incumplidas 1

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `2026-09/60-tesoreria/recaudo/gestiones.csv`
- `2026-09/60-tesoreria/recaudo/recaudos.csv`

La corrida quedó registrada como `2026-10-06-collections-check-1`. Su salida está en `estado-finanzas/900123456-banco-andino/corridas/salida-collections-check.md`.