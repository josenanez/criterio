# /criterio-finance:einvoice-check 

Términos vigentes: José Francisco Ñáñez los aceptó el 2026-10-06. El cruce de 2026-09 tiene dos señales para atender: una factura emitida sin registro contable y una diferencia de IVA en otra.

# Facturas electrónicas · Consultores del Pacífico Guatemalteco (sintéticos) · periodo 2026-09

**Entidad:** Consultores del Pacífico Guatemalteco (sintéticos) (71452362) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Clara, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `einvoice-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Cita |
|---|---|---|---|---|
| 1 | Una factura electrónica no tiene registro contable (`einvoice_not_recorded`) | factura emitida A1F0151AB-1000109 del 2026-09-28 por 32,760.00 sin registro contable | 32,760.00 | `2026-09/30-facturacion/emitidas/fe-A1F0151AB-1000109.xml` |
| 2 | El valor o el impuesto del XML no es el del registro (`einvoice_amount_mismatch`) | factura A1F0151AB-1000104: IVA 6,480.00 en el XML y 6,490.00 en libros | 10.00 | `2026-09/30-facturacion/emitidas/fe-A1F0151AB-1000104.xml` · `2026-09/10-contabilidad/libro-mayor.xlsx` filas 15 y 16 |

## El resultado

17 facturas y notas electrónicas procesadas · 16 cruzadas con su registro · 0 identificadas solo por la clave de acceso · 0 líneas de ventas o compras sin número de documento.

Sin opinión fiscal: lo que es criterio tributario queda como pregunta para la persona.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Nadie respondió; se tomó la sugerida en cada una, a partir de los documentos.

- ¿Es esta la carpeta de la entidad? → Sí: la única candidata, con 00-referencia/ y nueve periodos.
- ¿Cuál es la entidad? → Consultores del Pacífico Guatemalteco (sintéticos), NIT 71452362, Guatemala, GTQ.
- ¿Qué marco contable adoptó la entidad? → NIIF para las PYMES, según el perfil de Guatemala (F-33).
- ¿Cuál es el periodo que se está cerrando? → 2026-09, el último con 10-contabilidad/.
- ¿Qué cuentas cruzan las facturas? → Ventas 4135; compras 5135, 5145, 5195; IVA generado 2408; IVA descontable 2408.
- ¿Qué cuentas se concilian contra auxiliar y qué cuentas bancarias se esperan? → 1305 y 2205; bancos andino-15101 y pacifico-15102.
- ¿Qué checklist se usa? → El de la organización, 00-referencia/checklist-cierre.csv.
- ¿Quién aprueba el cierre y qué festivos hay? → Sofía León (C-09 del checklist); festivos: no se dieron.
- ¿Dónde se guarda el estado? → estado-finanzas/71452362-consultores-del-pacifico-guatemalteco-sinteticos.
- ¿Acepta los términos? → Sí, José Francisco Ñáñez, 2026-10-06.
- ¿Se marca la carpeta con _CRITERIO_FINANZAS.txt? → Sin respuesta explícita: no se marcó.

## Fuentes

- `2026-09/10-contabilidad/libro-mayor.xlsx`
- `2026-09/30-facturacion/emitidas/fe-A1F0151AB-1000104.xml`
- `2026-09/30-facturacion/emitidas/fe-A1F0151AB-1000109.xml`
- Fuentes técnicas: F-30, F-31, F-32 (families/criterio-cfo/FUENTES.es.md)

La corrida quedó registrada como `2026-10-06-einvoice-check-1`. El reporte está en `cierre/2026-09/reporte-einvoice-check.md`. La salida está en `corridas/salida-einvoice-check.md`.

Dos notas sobre esta corrida:
- El resumen de la corrida registrada dice 5 hallazgos, no 2. El reporte que le mostré trae 2 señales, y no sé de dónde sale la diferencia.
- Esta entidad es de Guatemala, así que no hizo falta el paso de conversión de Honduras.