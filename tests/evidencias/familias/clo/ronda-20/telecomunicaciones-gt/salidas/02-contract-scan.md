# /criterio-legal:contract-scan 

Las seis fichas de contrato ya existían de `legal-setup` y coinciden con sus documentos, así que no hubo nada que reextraer. Ya corrí el reporte y dejé registrada la corrida `2026-10-06-contract-scan-1`, con 5 hallazgos.

Los términos estaban vigentes y ya aceptados a nombre de José Francisco Ñáñez, así que no hizo falta registrarlos de nuevo. El inventario mostró los 63 archivos como nuevos y ninguno cambiado.

Las 5 señales, tal como las calculó el motor:

1. **CTR-5202, otrosí OT-1:** Luis Pérez Ajú firmó por la entidad sin facultad para ese monto según la matriz de atribuciones. El otrosí adiciona 2,940,000.00 y deja el contrato en 4,620,000.00.
2. **CTR-5202, pagos:** lo pagado suma 4,897,200.00 contra un valor de 4,620,000.00 con el otrosí, es decir 277,200.00 de más (`10-registro/pagos-2026-09-30.csv`, filas 6 y 7).
3. **CTR-5201:** el preaviso de no renovación venció el 2026-10-01 sin decisión registrada. Por la renovación automática, el contrato se prorroga el 2026-10-31.
4. **CTR-5204:** el informe mensual de agosto (OBL-1) venció el 2026-09-05 y no hay evidencia en `40-ejecucion/`. Lleva 31 días vencido.
5. **CTR-5203:** el contrato exige una garantía de calidad y no hay póliza aportada en `20-garantias/`.

No hubo preguntas ni nada sin procesar. Lo que muestra la salida está en `estado-legal/6638401K-operador-de-telecomunicaciones-del-altip/corridas/salida-contract-scan.md`. Como no hubo `record_issues`, no corregí ninguna ficha.

No emití opinión jurídica sobre ninguna de las señales. Si la facultad de firma, el pago excedido o el preaviso vencido tienen consecuencias, eso lo decide una persona.