# /criterio-payroll:payroll-wake 

Tocaba `payroll-scan` (documentos nuevos o revisión semanal) y lo corrí para 2026-11. No había peticiones abiertas. Los términos ya estaban vigentes, así que no hizo falta registrar la aceptación.

El motor encontró 5 señales abiertas:

1. **X06:** empleado activo y con pagos que no aparece en la planilla del IESS (700.00).
2. **X02:** salario de 450 para 40 horas semanales; el mínimo proporcional es 482 (diferencia de 32.00).
3. **X03:** aporte patronal del IESS liquidado en 91.35; con la tasa del 11.15 % sobre 900.00 son 100.35 (diferencia de 9.00).
4. **X04:** 10 horas suplementarias pagadas a 4.17; con el recargo del 50 % son 5.00 cada una (diferencia de 8.33).
5. **X05:** semana 2026-45 con un día de 5 horas extra, y el tope diario es 4.

No se calcularon décimo tercero, décimo cuarto ni fondos de reserva, porque sus reglas siguen por verificar en la fuente oficial.

El inventario no trajo documentos nuevos ni cambiados. Dos `foto.jpg` de candidatos quedaron ilegibles, y no afectan la nómina.

Registré las dos corridas (`payroll-scan` y `payroll-wake`). Los reportes quedaron en `estado-talento/1792345678001-almacenes-del-pacifico-sinteticos/`: el del motor en `nomina/2026-11/reporte-payroll-scan.md` y las salidas en `corridas/`.