# /criterio-payroll:overtime-check 

Periodo tomado: 2026-11, el de la fecha de la prueba, porque el argumento no traía uno. Los términos están vigentes. Abajo va el reporte del motor, tal cual.

# Las horas extra · Banco Cordillera Sintético · periodo 2026-11

**Entidad:** Banco Cordillera Sintético (901555123) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Mercedes, versión 2.0.2 · **Comando:** `overtime-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una hora extra, nocturna o dominical se pagó por debajo de su recargo (`overtime_rate_wrong`) | E09 · Horas extra diurnas: 15 horas pagadas a 13,068.18; con el recargo del 25 % sobre la hora de 10,952.38 son 13,690.48 cada una | 9.334,41 | — | — | `80-nomina/nomina-2026-06.csv` fila 60 · `CST art. 168 (Ley 50 de 1990 art. 24)` |

## El resultado

Este comando no tiene un resultado propio: lo que encontró está arriba, y cada revisión tiene su comando.

## Lo que no se pudo procesar

- `80-nomina/nomina-2026-06.csv`: conceptos sin equivalencia (payroll.concepts): Bonificación por desempeño; no entran al cálculo
- `80-nomina/nomina-2026-06.csv`: E05: tienen conceptos sin equivalencia; no se comparan sus aportes ni su base de cotización
- `config`: falta decir si la entidad está exonerada de los aportes a salud, SENA e ICBF (payroll.exonerated, E.T. art. 114-1): esos aportes no se comparan
- `nomina.json`: cesantias: la regla (CST art. 249; Ley 50 de 1990 art. 99) está por verificar en su fuente oficial; no se calcula
- `nomina.json`: intereses_cesantias: la regla (Ley 52 de 1975) está por verificar en su fuente oficial; no se calcula
- `nomina.json`: vacaciones: la regla (CST art. 186) está por verificar en su fuente oficial; no se calcula

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `80-nomina/nomina-2026-06.csv`
- `CST art. 168 (Ley 50 de 1990 art. 24)`

Una semana sobre el tope no dice quién la autorizó: eso lo responde la organización.

La corrida quedó registrada como `2026-11-16-overtime-check-1`.