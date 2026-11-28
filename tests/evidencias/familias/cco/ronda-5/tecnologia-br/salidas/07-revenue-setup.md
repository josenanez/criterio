# /criterio-revenue:revenue-setup comercial/45678901000175-solucoes-digitais-do-tiete

Soy Valeria. Pongo cada venta al lado de su política, su contrato y su factura; no apruebo descuentos ni liquido comisiones.

**Carpeta:** solo había una candidata, `comercial/45678901000175-solucoes-digitais-do-tiete`. Ya está marcada con `_CRITERIO_COMERCIAL.txt` (Soluções Digitais do Tietê, CNPJ 45678901000175) y tiene las seis subcarpetas, así que la tomé y no pregunté por la marca. Procesé 33 documentos; ninguno estaba fuera de lugar ni era ilegible.

**Exportaciones del CRM:** tres de Salesforce (2026-10-01, 2026-10-16 y 2026-11-03, con 20 filas cada una) y un historial de la fecha de cierre (2026-11-03, 13 filas). A ninguna le faltan columnas.

**Respuestas tomadas de los documentos y del setup de Augusto:**
- **Entidad y país:** CNPJ 45678901000175, Brasil, en BRL.
- **Periodo:** 2026-10.
- **Tablas de referencia:** la matriz de descuentos tiene 3 niveles y el plan de comisiones una sola tasa. La tabla de cuentas trae el CNPJ de cada cuenta y no falta ninguna.
- **Fichas de Fidel:** `estado-legal/45678901000175-solucoes-digitais-do-tiete/contratos`. Comprobé que tiene 7 contratos.
- **Fichas de Clara:** `estado-finanzas/45678901000175-solucoes-digitais-do-tiete`. Comprobé que tiene los cierres de 2026-09 y 2026-10.
- **Plazo para facturar:** 30 días, porque la política comercial no fija otro.
- **Rostrum:** las comisiones no se publican allí.
- **Estado:** `estado-comercial/45678901000175-solucoes-digitais-do-tiete`, el mismo de Augusto.

**Términos:** mostré el texto corto de los términos 1.6 tal cual. Quedaron aceptados por José Francisco Ñáñez el 2026-11-05, y el comprobante está en `.criterio/terminos/aceptacion-criterio-revenue-1.5.0-2026-11-05.md` y `.pdf`.

**Configuración:** quedó en `.criterio/ingresos/45678901000175-solucoes-digitais-do-tiete/config.json` y la validación no dio problemas.

**Cotizaciones:** llevé las 5 de `40-cotizaciones/` a la ficha de 2026-10.
- COT-2701 no trae aprobación escrita, así que quedó sin aprobador.
- COT-2704 va a OPP-2729, porque así lo dice el documento.

---

Dos oportunidades ganadas no tienen contrato y tres contratos firmados no tienen factura dentro del plazo. El cruce también encontró 3 señales de descuentos y 1 de comisiones; esas salen en `/criterio-revenue:discount-check` y en `/criterio-revenue:commission-check`.

# De lo ganado a la factura · Soluções Digitais do Tietê · periodo 2026-10

**Entidad:** Soluções Digitais do Tietê (45678901000175) · **Fecha de corte:** 2026-10-31 · **Procesado:** 2026-11-05 · **Agente:** Valeria, versión 1.5.0 · **Comando:** `won-to-invoice`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un contrato firmado no tiene su factura en la ficha de Clara dentro del plazo de facturación (`signed_without_invoice`) | CTR-2705: firmado con el cliente 61027005000100 el 2026-09-10 y las fichas de Clara no tienen una factura emitida a ese cliente hasta el 2026-10-10 | 400.000,00 | — | 26 | `contratos/CTR-2705.json` |
| 2 | Una oportunidad ganada no tiene su contrato firmado en la ficha de Fidel (`won_without_contract`) | OPP-2732 · Venda direta 32: ganada el 2026-10-07 por 200.000,00 y las fichas de Fidel no tienen un contrato firmado con el cliente 61027008000136 | 200.000,00 | — | 29 | `10-crm/oportunidades-2026-11-03.csv` fila 21 |
| 3 | Un contrato firmado no tiene su factura en la ficha de Clara dentro del plazo de facturación (`signed_without_invoice`) | CTR-2731: firmado con el cliente 61027010000105 el 2026-09-09 y las fichas de Clara no tienen una factura emitida a ese cliente hasta el 2026-10-09 | 200.000,00 | — | 27 | `contratos/CTR-2731.json` |
| 4 | Una oportunidad ganada no tiene su contrato firmado en la ficha de Fidel (`won_without_contract`) | OPP-2731 · Venda direta 31: ganada el 2026-10-06 por 150.000,00 y las fichas de Fidel no tienen un contrato firmado con el cliente 61027007000191 | 150.000,00 | — | 30 | `10-crm/oportunidades-2026-11-03.csv` fila 20 |
| 5 | Un contrato firmado no tiene su factura en la ficha de Clara dentro del plazo de facturación (`signed_without_invoice`) | CTR-2730: firmado con el cliente 61027009000180 el 2026-09-08 y las fichas de Clara no tienen una factura emitida a ese cliente hasta el 2026-10-08 | 150.000,00 | — | 28 | `contratos/CTR-2730.json` |

## El resultado

| Oportunidad ganada | Cuenta | Monto | Ganada | Contrato (Fidel) | Factura (Clara) |
|---|---|---|---|---|---|
| OPP-2701 · Renovação de licenças | 001A0000270000AaQZ | 600.000,00 | 2026-10-10 | CTR-2701 | FE-2701 |
| OPP-2702 · Projeto de expansão | 001A0000270001AaQZ | 900.000,00 | 2026-10-22 | CTR-2702 | FE-2702 |
| OPP-2731 · Venda direta 31 | 001A0000270007AaQZ | 150.000,00 | 2026-10-06 | — | — |
| OPP-2732 · Venda direta 32 | 001A0000270008AaQZ | 200.000,00 | 2026-10-07 | — | — |

| Contrato | Cliente | Firmado | Plazo de facturación | Factura | Estado |
|---|---|---|---|---|---|
| CTR-2701 | 61027000000170 | 2026-10-13 | 2026-11-12 | FE-2701 | facturado |
| CTR-2702 | 61027001000114 | 2026-10-24 | 2026-11-23 | FE-2702 | facturado |
| CTR-2703 | 61027004000158 | 2026-10-20 | 2026-11-19 | — | en plazo |
| CTR-2705 | 61027005000100 | 2026-09-10 | 2026-10-10 | — | vencido |
| CTR-2730 | 61027009000180 | 2026-09-08 | 2026-10-08 | — | vencido |
| CTR-2731 | 61027010000105 | 2026-09-09 | 2026-10-09 | — | vencido |

Plazo de facturación configurado: 30 días. Los contratos y las facturas son los de las fichas de Fidel y de Clara: no se vuelven a procesar.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- COT-2701 no trae aprobación escrita («Desconto dentro do nível sem aprovação»): ¿se registra sin aprobador? → Sí: se deja sin aprobador, como lo dice el documento; la matriz dice si el nivel la pedía.
- COT-2704 se asocia en el documento a OPP-2729, no a OPP-2704: ¿a cuál oportunidad va? → A OPP-2729, como lo dice el documento.

## Fuentes

- `10-crm/oportunidades-2026-11-03.csv`
- `contratos/CTR-2705.json`
- `contratos/CTR-2730.json`
- `contratos/CTR-2731.json`

---

**Cuándo vuelvo:** sin reloj. Nadie dio un sí explícito a la tarea programada, así que no la creé. A mano se corre con `/criterio-revenue:revenue-wake`.

La corrida quedó registrada como `2026-11-05-revenue-setup-1`. Lo que mostré está en `estado-comercial/45678901000175-solucoes-digitais-do-tiete/corridas/salida-revenue-setup.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.