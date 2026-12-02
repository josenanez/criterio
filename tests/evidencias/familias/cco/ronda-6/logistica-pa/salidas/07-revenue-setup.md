# /criterio-revenue:revenue-setup comercial/155745678-2-2019-operadora-logistica-de-colon-sintetica

Soy Valeria. Pongo cada venta al lado de su política, su contrato y su factura; no apruebo descuentos ni liquido comisiones.

**Carpeta:** 1. `comercial/155745678-2-2019-operadora-logistica-de-colon-sintetica`. Es la única candidata. Ya tiene la marca _CRITERIO_COMERCIAL.txt (Operadora Logística de Colón Sintética, RUC 155745678-2-2019) y las carpetas 00-referencia/, 10-crm/, 20-comite/, 30-evidencia/, 40-cotizaciones/ y 50-comisiones/. Trabajo sobre esa.

Respuestas tomadas de los documentos y de lo que ya fijó el setup de Augusto:
- **Entidad y país:** Operadora Logística de Colón Sintética, RUC 155745678-2-2019, Panamá, USD.
- **Periodo:** 2026-10.
- **Referencia:** en 00-referencia/ están la matriz de descuentos (3 niveles), el plan de comisiones y la tabla de cuentas. Las 11 cuentas traen su identificación.
- **CRM:** las tres exportaciones son de HubSpot (2026-10-01, 2026-10-16 y 2026-11-03). Cada una tiene 18 filas y no le falta ninguna columna. La cuenta sale de «Associated Company».
- **Contratos de Fidel:** `estado-legal/155745678-2-2019-operadora-logistica-de-colon-sintetica/contratos`. Comprobé la ruta y tiene fichas.
- **Facturación de Clara:** `estado-finanzas/155745678-2-2019-operadora-logistica-de-colon-sintetica`. Comprobé la ruta y tiene fichas de cierre.
- **Días para facturar un contrato firmado:** 30, porque la política comercial no fija otro plazo.
- **Comisiones en Rostrum:** no.
- **Dónde guardo lo que encuentro:** `estado-comercial/155745678-2-2019-operadora-logistica-de-colon-sintetica`.
- **Marca de la carpeta:** ya estaba, así que no dejé otra.

**Términos:** Criterio entrega a la dirección análisis contrastado contra la evidencia: cada cifra, cada señal y cada vencimiento con la cita del documento del que sale. No sustituye el juicio de quien decide ni la asesoría profesional: la decisión, y su verificación, son de quien la firma. Procesa los documentos que usted le indique y dice lo que muestran; lo que se acordó fuera de ellos no lo conoce. Lo ejecuta un modelo de lenguaje (LLM), que puede equivocarse, y por eso ningún dato llega sin su fuente. Sus documentos se procesan en la infraestructura de la plataforma de IA donde lo ejecuta, no solo en su equipo. Cada versión se prueba antes de publicarse y su evidencia es pública; la garantía y la responsabilidad son las de la licencia Apache 2.0. Se acepta una vez y deja un comprobante en Markdown y PDF con su huella SHA-256; actualizar no pide aceptar de nuevo, salvo que estos términos cambien. Términos completos y nota legal: https://www.josenanez.com/es/agents/criterio-pmo/legal

José Francisco Ñáñez los aceptó el 2026-11-05.
- **Comprobante:** `.criterio/terminos/aceptacion-criterio-revenue-1.6.0-2026-11-05.md`, con su versión `.pdf` al lado.
- **Configuración:** `.criterio/ingresos/155745678-2-2019/config.json`.

Procesé las 5 cotizaciones de 40-cotizaciones/ y las pasé a la ficha del periodo (`ingresos/2026-10/ficha.json`).

---

# De lo ganado a la factura · Operadora Logística de Colón Sintética · periodo 2026-10

**Entidad:** Operadora Logística de Colón Sintética (155745678-2-2019) · **Fecha de corte:** 2026-10-31 · **Procesado:** 2026-11-05 · **Agente:** Valeria, versión 1.6.0 · **Comando:** `won-to-invoice`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un contrato firmado no tiene su factura en la ficha de Clara dentro del plazo de facturación (`signed_without_invoice`) | CTR-2805: firmado con el cliente 830028005 el 2026-09-10 y las fichas de Clara no tienen una factura emitida a ese cliente hasta el 2026-10-10 | 144,000.00 | — | 26 | `contratos/CTR-2805.json` |
| 2 | Una oportunidad ganada no tiene su contrato firmado en la ficha de Fidel (`won_without_contract`) | OPP-2808 · Venta de equipos: ganada el 2026-10-05 por 90,000.00 y las fichas de Fidel no tienen un contrato firmado con el cliente 830028002 | 90,000.00 | — | 31 | `10-crm/hubspot-crm-exports-deals-2026-11-03.csv` fila 9 |
| 3 | Una oportunidad ganada no tiene su contrato firmado en la ficha de Fidel (`won_without_contract`) | OPP-2829 · Venta directa 29: ganada el 2026-10-07 por 72,000.00 y las fichas de Fidel no tienen un contrato firmado con el cliente 830028008 | 72,000.00 | — | 29 | `10-crm/hubspot-crm-exports-deals-2026-11-03.csv` fila 19 |
| 4 | Un contrato firmado no tiene su factura en la ficha de Clara dentro del plazo de facturación (`signed_without_invoice`) | CTR-2831: firmado con el cliente 830028010 el 2026-09-09 y las fichas de Clara no tienen una factura emitida a ese cliente hasta el 2026-10-09 | 72,000.00 | — | 27 | `contratos/CTR-2831.json` |
| 5 | Una oportunidad ganada no tiene su contrato firmado en la ficha de Fidel (`won_without_contract`) | OPP-2828 · Venta directa 28: ganada el 2026-10-06 por 54,000.00 y las fichas de Fidel no tienen un contrato firmado con el cliente 830028007 | 54,000.00 | — | 30 | `10-crm/hubspot-crm-exports-deals-2026-11-03.csv` fila 18 |
| 6 | Un contrato firmado no tiene su factura en la ficha de Clara dentro del plazo de facturación (`signed_without_invoice`) | CTR-2830: firmado con el cliente 830028009 el 2026-09-08 y las fichas de Clara no tienen una factura emitida a ese cliente hasta el 2026-10-08 | 54,000.00 | — | 28 | `contratos/CTR-2830.json` |

## El resultado

| Oportunidad ganada | Cuenta | Monto | Ganada | Contrato (Fidel) | Factura (Clara) |
|---|---|---|---|---|---|
| OPP-2801 · Renovación de licencias | Importadora Zona Libre Sintética S.A. | 216,000.00 | 2026-10-10 | CTR-2801 | FE-2801 |
| OPP-2802 · Proyecto de expansión | Exportadora de Café de Chiriquí Sintética S.A. | 324,000.00 | 2026-10-22 | CTR-2802 | FE-2802 |
| OPP-2808 · Venta de equipos | Distribuidora de Repuestos del Istmo Sintética S.A. | 90,000.00 | 2026-10-05 | — | — |
| OPP-2828 · Venta directa 28 | Cliente Comercial 2850 S.A. | 54,000.00 | 2026-10-06 | — | — |
| OPP-2829 · Venta directa 29 | Cliente Comercial 2851 S.A. | 72,000.00 | 2026-10-07 | — | — |

| Contrato | Cliente | Firmado | Plazo de facturación | Factura | Estado |
|---|---|---|---|---|---|
| CTR-2801 | 830028000 | 2026-10-13 | 2026-11-12 | FE-2801 | facturado |
| CTR-2802 | 830028001 | 2026-10-24 | 2026-11-23 | FE-2802 | facturado |
| CTR-2803 | 830028004 | 2026-10-20 | 2026-11-19 | — | en plazo |
| CTR-2805 | 830028005 | 2026-09-10 | 2026-10-10 | — | vencido |
| CTR-2830 | 830028009 | 2026-09-08 | 2026-10-08 | — | vencido |
| CTR-2831 | 830028010 | 2026-09-09 | 2026-10-09 | — | vencido |

Plazo de facturación configurado: 30 días. Los contratos y las facturas son los de las fichas de Fidel y de Clara: no se vuelven a procesar.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `10-crm/hubspot-crm-exports-deals-2026-11-03.csv`
- `contratos/CTR-2805.json`
- `contratos/CTR-2830.json`
- `contratos/CTR-2831.json`

---

**Cuándo vuelvo:** sin reloj, porque en esta sesión no hay nadie que pueda aceptar la tarea programada. Para correrlo a mano: `/criterio-revenue:revenue-wake`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.

---

La salida quedó en `estado-comercial/155745678-2-2019-operadora-logistica-de-colon-sintetica/corridas/salida-revenue-setup.md`, y la corrida se registró como `2026-11-05-revenue-setup-1`, con 9 hallazgos. El cruce también encontró 3 descuentos fuera de la matriz, pero este reporte solo cubre de lo ganado a la factura. Se ven con `/criterio-revenue:discount-check`.