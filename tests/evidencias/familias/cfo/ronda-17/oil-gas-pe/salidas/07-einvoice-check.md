# /criterio-finance:einvoice-check 

Cruce de las facturas electrónicas de 2026-09 contra ventas, compras e IGV: dos señales para atender. Todo lo que llegó se procesó.

# Facturas electrónicas · Gas Natural del Cusco (sintética) · periodo 2026-09

**Entidad:** Gas Natural del Cusco (sintética) (20770000018) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Clara, versión 1.8.0 · **Aprueba:** Sofía León

## Lo que hay que atender

| # | Señal | Qué | Monto | Cita |
|---|---|---|---|---|
| 1 | Mismo CUFE o clave de acceso registrado dos veces (`einvoice_duplicate`) | El mismo RUC, tipo, serie y número aparece en 2 archivos (F001-00000102) | 16,225.00 | `fe-F001-00000102-reenviada.xml` · `fe-F001-00000102.xml` |
| 2 | El valor o impuesto del XML no es el del registro (`einvoice_amount_mismatch`) | Factura F001-00000104: IGV 7,875.00 en el XML y 7,885.00 en libros | 10.00 | `fe-F001-00000104.xml` · `libro-mayor.xlsx` filas 15 y 16 |

## El resultado

18 facturas y notas electrónicas procesadas · 18 cruzadas con su registro · 0 identificadas solo por la clave de acceso · 0 líneas de ventas o compras sin número de documento.

Sin opinión fiscal: lo que es criterio tributario queda como pregunta para la persona.

## Preguntas que se resolvieron con la respuesta sugerida

- Marco contable NIIF (versión 2024, Res. 002-2024-EF/30): ningún documento lo dice, se tomó la respuesta sugerida.
- Festivos: no sé.
- Términos aceptados por José Francisco Ñáñez, versión 1.6, 2026-10-06.

El reporte completo está en `estado-finanzas/20770000018/cierre/2026-09/reporte-einvoice-check.md`. La corrida quedó registrada como `2026-10-06-einvoice-check-1`.