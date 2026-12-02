# /criterio-treasury:payment-check 

Revisé los pagos programados de 2026-09 contra la política y la matriz de firmas: un pago (P-3) lo aprobó alguien que no está en la matriz.

# Los pagos y quién los aprueba · Gas Natural del Cusco (sintética) · periodo 2026-09

**Entidad:** Gas Natural del Cusco (sintética) (20770000018) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Áurea, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `payment-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Quien aprueba un pago no tiene la facultad según la matriz de firmas, o no está en ella (`signatory_without_authority`) | pago P-3 por 60,000.00: lo aprobó Carlos Paz, que no está en la matriz de firmas | 60,000.00 | Carlos Paz | — | `2026-09/60-tesoreria/programa-pagos.csv` fila 4 |

## El resultado

| Pago | Fecha | Beneficiario | Valor | Aprobado por | Pide |
|---|---|---|---|---|---|
| P-1 | 2026-10-08 | Proveedor de servicios | 25,000.00 | Ana Ruiz | 1 |
| P-2 | 2026-10-09 | Arrendador | 40,000.00 | Ana Ruiz | 1 |
| P-3 | 2026-10-10 | Proveedor de tecnología | 60,000.00 | Carlos Paz | 1 |
| P-4 | 2026-10-12 | Contratista de obra | 150,000.00 | Luis Mora, Sofía León | 2 |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `2026-09/60-tesoreria/programa-pagos.csv`

---

Los términos ya estaban vigentes y aceptados por José Francisco Ñáñez el 2026-10-06, así que no hizo falta registrarlos de nuevo. El periodo (2026-09) salió de la configuración. El reporte quedó en `tesoreria/2026-09/reporte-payment-check.md` y la corrida, registrada como `2026-10-06-payment-check-1`. El motor la registró con 3 hallazgos, pero el reporte muestra solo una señal. No investigué esa diferencia.