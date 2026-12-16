# /criterio-payroll:payroll-wake 

Hoy tocaba `payroll-scan` y lo corrí sobre el periodo 2026-06. Salió sin señales abiertas y sin peticiones pendientes. Los términos ya estaban vigentes, así que no registré ninguna aceptación.

- **Documentos:** no hay nuevos ni cambiados. Un archivo no se pudo leer: `30-candidatos/VAC-31/CAN-406/diploma.jpg`, porque el formato .jpg no está soportado.
- **Periodo:** el motor no me dio el periodo. Usé 2026-06 porque los archivos de nómina, provisiones y planilla son de ese mes.
- **No procesado:** el reporte lista seis puntos que el motor no calculó:
  - **Concepto sin equivalencia:** "Bonificación por desempeño" no tiene equivalencia. Por eso no se comparan los aportes ni la base de cotización de E05. Hay que confirmarlo con `/criterio-payroll:payroll-setup`.
  - **Exoneración sin definir:** falta decir si la entidad está exonerada de los aportes a salud, SENA e ICBF. Esos aportes no se comparan.
  - **Reglas sin verificar:** cesantías, intereses de cesantías y vacaciones tienen reglas por verificar en su fuente oficial, así que no se calculan.

El reporte completo quedó en `estado-talento/900777888-cooperativa-control-sintetica/nomina/2026-06/reporte-payroll-scan.md`. Registré las dos corridas: `2026-11-16-payroll-scan-2` y `2026-11-16-payroll-wake-1`.