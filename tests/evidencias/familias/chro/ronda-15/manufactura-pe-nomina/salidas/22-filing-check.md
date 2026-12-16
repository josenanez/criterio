# /criterio-payroll:filing-check 

Corrí `filing-check` para el periodo 2026-10, el mes anterior a la fecha de la prueba. Nadie indicó el periodo, así que lo elegí yo. Los términos ya estaban vigentes y aceptados, así que no registré ninguna aceptación nueva.

El reporte encontró una señal:

- **P07:** la planilla reporta 20 días y la nómina y el maestro dan 30. Está en `90-aportes/plame-2026-11.csv` fila 8 y en `80-nomina/maestro-empleados.csv` fila 8.

Lo que no se pudo procesar:

- **Bono de producción:** no tiene equivalencia en los conceptos, así que no entra al cálculo.
- **P06:** tiene conceptos sin equivalencia, así que no se comparan sus aportes ni su base de cotización.
- **CTS y vacaciones:** su regla (DS 001-97-TR y DL 713) está por verificar en la fuente oficial, así que no se calculan.

Las citas del reporte apuntan a `plame-2026-11.csv` y `nomina-2026-11.csv`, aunque el periodo pedido fue 2026-10. No lo verifiqué. Conviene confirmar que esos archivos corresponden al periodo que se quería revisar.

El reporte sale tal cual lo escribe el motor. Guardé lo mostrado en `estado-talento/20608765432-ensambladora-del-callao-sintetica/corridas/salida-filing-check.md`. La corrida quedó registrada con el id `2026-11-16-filing-check-1`.