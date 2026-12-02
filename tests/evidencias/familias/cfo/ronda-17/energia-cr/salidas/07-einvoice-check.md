# /criterio-finance:einvoice-check 

Cruce de las facturas de 2026-09 contra el libro mayor: hay dos señales por atender, una factura emitida sin registro y una diferencia de IVA en otra.

# Facturas electrónicas · Generadora Eólica de Guanacaste (sintética) · periodo 2026-09

**Entidad:** Generadora Eólica de Guanacaste (sintética) (3101778341) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Clara, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `einvoice-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Cita |
|---|---|---|---|---|
| 1 | Factura sin registro contable (`einvoice_not_recorded`) | Factura emitida 00100001010000000109 del 2026-09-28 por 8.898.750,00, sin registro contable | 8.898.750,00 | `2026-09/30-facturacion/emitidas/fe-00100001010000000109.xml` |
| 2 | El valor o el impuesto del XML no es el del registro (`einvoice_amount_mismatch`) | Factura 00100001010000000104: IVA 1.140.750,00 en el XML y 1.140.760,00 en libros | 10,00 | `fe-00100001010000000104.xml` · `libro-mayor.csv` filas 15 y 16 |

## El resultado

17 facturas y notas electrónicas procesadas · 16 cruzadas con su registro · 0 identificadas solo por la clave de acceso · 0 líneas de ventas o compras sin número de documento.

Sin opinión fiscal: lo que es criterio tributario queda como pregunta para la persona.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- Carpeta, entidad, periodo, cuentas, checklist, aprobadora (Sofía León) y términos (José Francisco Ñáñez, 2026-10-06): se tomaron de la configuración.
- Marco contable: NIIF para las PYMES o NIIF completas (F-36). Ningún documento dice cuál, así que sigue por confirmar.
- Festivos: no se tienen a mano.

## Fuentes

- `2026-09/10-contabilidad/libro-mayor.csv`
- `2026-09/30-facturacion/emitidas/fe-00100001010000000104.xml` y `…109.xml`
- Fuentes técnicas: F-34, F-35 (`families/criterio-cfo/FUENTES.es.md`)

Dejé la corrida registrada como `2026-10-06-einvoice-check-1`. El texto completo está en `estado-finanzas/3101778341-generadora-eolica-de-guanacaste-sintetica/corridas/salida-einvoice-check.md`.

En esta versión de la salida resumí las preguntas en tres líneas. La tabla completa está en `cierre/2026-09/reporte-einvoice-check.md`.