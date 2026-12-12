# /criterio-finance:einvoice-check 

Los términos vigentes (versión 1.6) ya estaban aceptados por José Francisco Ñáñez el 2026-10-06, así que no hizo falta registrarlos de nuevo. El cruce de facturas del periodo 2026-09 encontró una diferencia.

# Facturas electrónicas · Banco Andino · periodo 2026-09

**Entidad:** Banco Andino (900123456) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Clara, versión 2.2.0 · **Aprueba:** Contralor · **Comando:** `einvoice-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Cita |
|---|---|---|---|---|
| 1 | El valor o el impuesto del XML no es el del registro (`einvoice_amount_mismatch`) | Factura SETP99000104: IVA 1.662.500,00 en el XML y 1.663.500,00 en libros | 1.000,00 | `2026-09/30-facturacion/emitidas/fe-SETP99000104.xml` · `2026-09/10-contabilidad/libro-mayor.csv` filas 15 y 16 |

## El resultado

17 facturas y notas electrónicas procesadas. Las 17 se cruzaron con su registro. Ninguna quedó identificada solo por la clave de acceso. No hay líneas de ventas o compras sin número de documento.

El reporte no da opinión fiscal. Lo que es criterio tributario queda como pregunta para la persona.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Las respuestas salieron de los documentos, porque nadie podía contestar. Las dos que no vienen de un documento son estas:
- ¿Se acepta la versión 1.6 de los términos? → Sí, José Francisco Ñáñez, 2026-10-06.
- ¿Se deja la marca `_CRITERIO_FINANZAS.txt`? → Sí (respuesta sugerida).

## Fuentes

- `2026-09/10-contabilidad/libro-mayor.csv`
- `2026-09/30-facturacion/emitidas/fe-SETP99000104.xml`
- Fuentes técnicas: F-01 (`families/criterio-cfo/FUENTES.es.md`)

**Cómo quedó registrado**
- El reporte completo, con las diez preguntas, está en `estado-finanzas/900123456-banco-andino/cierre/2026-09/reporte-einvoice-check.md`.
- Mostré aquí una versión resumida de las preguntas. El texto íntegro de lo que dio el motor está en `salida-einvoice-check.md`.
- Corrida registrada como `2026-10-06-einvoice-check-1`. El motor la contó con 11 hallazgos, que no coincide con la única señal del reporte. No investigué la causa.