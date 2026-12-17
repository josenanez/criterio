# /criterio-finance:einvoice-check 

Términos vigentes (versión 1.6, aceptados por José Francisco Ñáñez el 2026-10-06). Cruce de las facturas de CR del periodo 2026-09 contra ventas 4135, compras 5135/5145/5195 e IVA 2408.

# Facturas electrónicas · Aseguradora del Pacífico Central (sintética) · periodo 2026-09

**Entidad:** Aseguradora del Pacífico Central (sintética) (3101516239) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Clara, versión 2.4.2 · **Aprueba:** Gerencia financiera · **Comando:** `einvoice-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una factura electrónica emitida o recibida no tiene registro contable (`einvoice_not_recorded`) | factura emitida 00100001010000000109 del 2026-09-28 por 7.458.000,00 sin registro contable | 7.458.000,00 | — | — | `2026-09/30-facturacion/emitidas/fe-00100001010000000109.xml` |
| 2 | El valor o el impuesto del XML no es el del registro (`einvoice_amount_mismatch`) | factura 00100001010000000104: IVA 750.750,00 en el XML y 750.760,00 en libros | 10,00 | — | — | `2026-09/30-facturacion/emitidas/fe-00100001010000000104.xml` · `2026-09/10-contabilidad/libro-mayor.csv` fila 15 · `2026-09/10-contabilidad/libro-mayor.csv` fila 16 |

## El resultado

17 facturas y notas electrónicas procesadas · 16 cruzadas con su registro · 0 identificadas solo por la clave de acceso · 0 líneas de ventas o compras sin número de documento.

Sin opinión fiscal: lo que es criterio tributario queda como pregunta para la persona.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Cuál es el periodo que se está cerrando? → 2026-09 (el último con 10-contabilidad/)
- ¿Qué cuentas cruzan las facturas? → Las que salen de los datos: ventas 4135, compras 5135/5145/5195, IVA 2408
- ¿Qué cuentas se concilian contra auxiliar y cuáles son puente? → 1305, 2205 y 2905 (con auxiliar en el periodo); puente: 2905
- ¿El checklist está aprobado? → No: se usa el de la organización y queda sin aprobar hasta que una persona lo apruebe
- ¿Quién aprueba el cierre? → Gerencia financiera (no hay un nombre en los documentos)
- ¿Se deja la marca _CRITERIO_FINANZAS.txt? → No: sesión sin interfaz, no se escribe dentro de los documentos

## Fuentes

- `2026-09/10-contabilidad/libro-mayor.csv`
- `2026-09/30-facturacion/emitidas/fe-00100001010000000104.xml`
- `2026-09/30-facturacion/emitidas/fe-00100001010000000109.xml`
- Fuentes técnicas: F-34, F-35 (families/criterio-cfo/FUENTES.es.md)

La corrida quedó registrada como `2026-10-06-einvoice-check-1`.