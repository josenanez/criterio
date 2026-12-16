# /criterio-payroll:overtime-check 

Corrí `overtime-check` para el periodo 2026-10, el mes anterior a la fecha de prueba (2026-11-16). No me dieron el periodo, así que lo elegí yo. Los términos (versión 1.6) ya estaban vigentes, así que no registré ninguna aceptación nueva.

# Las horas extra · Almacenes del Pacífico (sintéticos) · periodo 2026-10

**Entidad:** Almacenes del Pacífico (sintéticos) (1792345678001) · **Fecha de corte:** 2026-11-16 · **Agente:** Mercedes, versión 2.0.2

## Lo que hay que atender

| # | Señal | Qué | Monto | Cita |
|---|---|---|---|---|
| 1 | Una hora extra se pagó por debajo de su recargo (`overtime_rate_wrong`) | X04 · Horas suplementarias: 10 horas pagadas a 4.17. Con el recargo del 50 % sobre la hora de 3.33, cada una debía pagarse a 5.00. | 8.33 | `80-nomina/nomina-2026-11.csv` fila 12 · Código del Trabajo arts. 49 y 55 |

## Lo que no se pudo procesar

El motor no calculó tres reglas porque su fuente oficial está por verificar:
- Decimotercero (Código del Trabajo art. 111).
- Decimocuarto (Código del Trabajo art. 113).
- Fondos de reserva (Ley de Seguridad Social).

No hubo preguntas en esta corrida.

La cita de la señal apunta a `nomina-2026-11.csv`, aunque el periodo es 2026-10. Lo copié tal como lo dio el motor y no lo verifiqué.

La corrida quedó registrada como `2026-11-16-overtime-check-1`, con 5 hallazgos. Guardé lo mostrado en `estado-talento/1792345678001-almacenes-del-pacifico-sinteticos/corridas/salida-overtime-check.md`. El motor guardó su propio reporte en `<estado>/nomina/2026-10/reporte-overtime-check.md`.