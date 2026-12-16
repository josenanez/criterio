# /criterio-payroll:payroll-wake 

Hoy tocaba `payroll-scan` (documentos nuevos o revisión semanal). Lo corrí para el periodo 2026-11 y dejó 5 señales abiertas. El concepto «Bono de producción» no tiene equivalencia y quedó fuera del cálculo hasta confirmarlo con `/criterio-payroll:payroll-setup`. Dos archivos `foto.jpg` en 30-candidatos no se pudieron leer (formato no soportado).

# Qué cambió en la nómina · Ensambladora del Callao (sintética) · periodo 2026-11

**Entidad:** Ensambladora del Callao (sintética) (20608765432) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Mercedes, versión 2.0.2 · **Comando:** `payroll-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Cita |
|---|---|---|---|---|
| 1 | Lo provisionado de una prestación es menos que lo causado (`benefit_underprovisioned`) | P05 · gratificacion: provisionado 1,000.00; lo causado desde el 2026-07-01 es 1,500.00 | 500.00 | `80-nomina/provisiones-2026-11.csv` fila 6 · `80-nomina/maestro-empleados.csv` fila 6 · `Ley 27735; DS 005-2002-TR art. 4; Ley 30334` |
| 2 | El mismo pago aparece dos veces en el periodo (`duplicate_payment`) | P06 · Bono de producción: el mismo pago de 150.00 aparece dos veces | 150.00 | `80-nomina/nomina-2026-11.csv` filas 23 y 24 |
| 3 | Un aporte no es su tasa sobre su base (`contribution_miscalculated`) | P03 · essalud: se liquidaron 200.00; con la tasa del 9 % sobre la base de 2,500.00 son 225.00 | 25.00 | `80-nomina/nomina-2026-11.csv` fila 12 · `Ley 26790 art. 6` |
| 4 | Una hora extra se pagó por debajo de su recargo (`overtime_rate_wrong`) | P04 · Horas extras 25%: 10 horas pagadas a 11.00; con el recargo del 25 % sobre la hora de 10.00 son 12.50 cada una | 15.00 | `80-nomina/nomina-2026-11.csv` fila 14 · `DS 007-2002-TR arts. 8 y 10` |
| 5 | La planilla no reporta los días que dan la nómina y el maestro (`filing_mismatch`) | P07: la planilla reporta 20 días y la nómina y el maestro dan 30 | — | `90-aportes/plame-2026-11.csv` fila 8 · `80-nomina/maestro-empleados.csv` fila 8 |

## Lo que no se pudo procesar

- «Bono de producción» no tiene equivalencia y no entra al cálculo. Por eso no se comparan los aportes ni la base de P06.
- CTS: la regla (DS 001-97-TR) está por verificar en su fuente oficial y no se calcula.
- Vacaciones: la regla (DL 713) está por verificar en su fuente oficial y no se calcula.

Mercedes no hizo preguntas en esta corrida. El reporte completo está en `estado-talento/…/nomina/2026-11/reporte-payroll-scan.md`. Las corridas de `payroll-scan` y `payroll-wake` quedaron registradas con el caso 2026-11.