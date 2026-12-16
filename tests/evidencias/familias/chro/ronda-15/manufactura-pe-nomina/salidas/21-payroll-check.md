# /criterio-payroll:payroll-check 

Términos vigentes; periodo 2026-11 (el del corte 2026-11-16). Hay dos señales para atender y cuatro puntos que no se pudieron procesar.

# La nómina contra la ley · Ensambladora del Callao (sintética) · periodo 2026-11

**Entidad:** Ensambladora del Callao (sintética) (20608765432) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Mercedes, versión 2.0.2 · **Comando:** `payroll-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Cita |
|---|---|---|---|---|
| 1 | El mismo pago aparece dos veces en el periodo (`duplicate_payment`) | P06 · Bono de producción: el mismo pago de 150.00 aparece dos veces | 150.00 | `80-nomina/nomina-2026-11.csv` filas 23 y 24 |
| 2 | Un aporte no es su tasa sobre su base (`contribution_miscalculated`) | P03 · essalud: se liquidaron 200.00; con la tasa del 9 % sobre la base de 2,500.00 son 225.00 | 25.00 | `80-nomina/nomina-2026-11.csv` fila 12 · Ley 26790 art. 6 |

## El resultado

Este comando no tiene un resultado propio. Lo que encontró está arriba, y cada revisión tiene su comando.

## Lo que no se pudo procesar

- Bono de producción no tiene equivalencia de concepto, así que no entra al cálculo. Por eso no se comparan los aportes ni la base de cotización de P06.
- CTS: la regla (DS 001-97-TR) está por verificar en su fuente oficial, así que no se calcula.
- Vacaciones: la regla (DL 713) está por verificar en su fuente oficial, así que no se calcula.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `80-nomina/nomina-2026-11.csv`
- Ley 26790 art. 6; SUNAT, tasa del aporte a EsSalud

La corrida quedó registrada con el id `2026-11-16-payroll-check-1`.

El motor devolvió cinco señales en total. Tres son de otras revisiones y no salen en este reporte: provisión de prestaciones, horas extra y planilla. Cada una se ve con su comando. Mostré el reporte resumido: quité las columnas vacías Responsable y Días. El archivo guardado en `corridas/salida-payroll-check.md` trae el reporte completo, tal como lo escribió el motor.