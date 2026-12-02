# /criterio-treasury:payment-check 

Un pago programado, P-3, está aprobado por alguien que no figura en la matriz de firmas. Los demás cumplen lo que pide la política.

# Los pagos y quién los aprueba · Consultores del Pacífico Guatemalteco (sintéticos) · periodo 2026-09

**Entidad:** Consultores del Pacífico Guatemalteco (sintéticos) (71452362) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Áurea, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `payment-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Quien aprueba un pago no tiene la facultad según la matriz de firmas, o no está en ella (`signatory_without_authority`) | pago P-3 por 108,000.00: lo aprobó Carlos Paz, que no está en la matriz de firmas | 108,000.00 | Carlos Paz | — | `2026-09/60-tesoreria/programa-pagos.xlsx` fila 4 |

## El resultado

| Pago | Fecha | Beneficiario | Valor | Aprobado por | Pide |
|---|---|---|---|---|---|
| P-1 | 2026-10-08 | Proveedor de servicios | 45,000.00 | Ana Ruiz | 1 |
| P-2 | 2026-10-09 | Arrendador | 72,000.00 | Ana Ruiz | 1 |
| P-3 | 2026-10-10 | Proveedor de tecnología | 108,000.00 | Carlos Paz | 1 |
| P-4 | 2026-10-12 | Contratista de obra | 270,000.00 | Luis Mora, Sofía León | 2 |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `2026-09/60-tesoreria/programa-pagos.xlsx`

La corrida quedó registrada como `2026-10-06-payment-check-1`.

Los términos (versión 1.6) ya estaban vigentes y aceptados con la versión 1.8.0, así que no hizo falta registrar una aceptación nueva a nombre de José Francisco Ñáñez. El motor no me hizo ninguna otra pregunta.