# /criterio-finance:einvoice-check 

Cruce de las 17 facturas de septiembre de 2026 contra el mayor: 16 cruzan con su registro y 2 levantan señal. Los términos (versión 1.6) ya estaban vigentes, aceptados por José Francisco Ñáñez el 2026-10-06. En Paraguay las facturas son XML, así que no hizo falta convertir nada.

Antes del reporte, dos líneas mías: el motor levantó una señal por falta de registro contable y otra por factura fuera de la vigencia de su timbrado. No hay opinión fiscal; eso queda para la persona.

# Facturas electrónicas · Transportes del Chaco (sintéticos) · periodo 2026-09

**Entidad:** Transportes del Chaco (sintéticos) (88845274-8) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Clara, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `einvoice-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una factura electrónica emitida o recibida no tiene registro contable (`einvoice_not_recorded`) | factura emitida 001-001-0000109 del 2026-09-28 por 36.300.000,00 sin registro contable | 36.300.000,00 | — | — | `2026-09/30-facturacion/emitidas/fe-001-001-0000109.xml` |
| 2 | Una factura recibida cae fuera de su autorización: en Paraguay, emitida antes de la vigencia de su timbrado, y SIFEN la rechaza (`invoice_outside_authorization`) | factura recibida 002-001-0000201 del 88163301: se emitió el 2026-09-07, antes del inicio de la vigencia de su timbrado 53020950, el 2026-09-10 (validación 1103) | 25.608.000,00 | — | — | `2026-09/30-facturacion/recibidas/fr-002-001-0000201.xml` |

## El resultado

17 facturas y notas electrónicas procesadas · 16 cruzadas con su registro · 0 identificadas solo por la clave de acceso · 0 líneas de ventas o compras sin número de documento.

Sin opinión fiscal: lo que es criterio tributario queda como pregunta para la persona.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Cuál es la carpeta de documentos de la entidad? → finanzas/88845274-8-transportes-del-chaco-sinteticos (la única candidata: tiene 00-referencia/ y 9 periodos)
- ¿Cuál es la entidad: nombre, identificación fiscal, país y moneda? → Transportes del Chaco (sintéticos), RUC 88845274-8, Paraguay, PYG
- ¿Qué marco contable aplica la entidad? → Normas nacionales del Consejo de Contadores Públicos del Paraguay (FUENTES F-42)
- ¿Cuál es el periodo que se está cerrando? → 2026-09
- ¿Qué cuentas cruzan las facturas? → Ventas 4135 (9 facturas), compras 5135 (3), 5145 (2) y 5195 (2), IVA generado 2408 (9) e IVA descontable 2408 (7)
- ¿Qué cuentas se concilian y qué bancos se esperan? → 1305 y 2205; andino-16301 y pacifico-16302
- ¿Qué checklist del cierre se usa? → 00-referencia/checklist-cierre.xlsx
- ¿Quién aprueba el cierre y qué festivos hay? → Sofía León; festivos: ninguno en los documentos
- ¿Dónde guardo el estado? → estado-finanzas/88845274-8-transportes-del-chaco-sinteticos
- ¿Acepta los términos de esta versión? → Sí, José Francisco Ñáñez, 2026-10-06
- ¿Dejo el archivo _CRITERIO_FINANZAS.txt en la carpeta? → Sí

## Fuentes

- `2026-09/30-facturacion/emitidas/fe-001-001-0000109.xml`
- `2026-09/30-facturacion/recibidas/fr-002-001-0000201.xml`
- Fuentes técnicas: F-40, F-41 (families/criterio-cfo/FUENTES.es.md)

La corrida quedó registrada como `2026-10-06-einvoice-check-1` y el motor la cuenta con 5 hallazgos. Esa cifra no coincide con las 2 señales del reporte y no la verifiqué. El reporte completo está en `cierre/2026-09/reporte-einvoice-check.md`. Lo que le mostré a la persona está en `corridas/salida-einvoice-check.md`. Ese archivo lleva mis dos líneas de arriba como encabezado, antes del reporte.