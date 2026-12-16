# /criterio-payroll:payroll-scan 

Términos vigentes, no hizo falta registrarlos de nuevo. Apareció un concepto sin equivalencia en la nómina (Bonificación por desempeño): queda fuera del cálculo hasta confirmarlo con `/criterio-payroll:payroll-setup`. También falta decir en la configuración si la entidad está exonerada de salud, SENA e ICBF.

# Qué cambió en la nómina · Cooperativa Control Sintética · periodo 2026-06

**Entidad:** Cooperativa Control Sintética (900777888) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Mercedes, versión 2.0.2 · **Comando:** `payroll-scan`

## Lo que hay que atender

Nada abierto en lo que procesa este comando.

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

- Sin documentos citados.

La corrida quedó registrada como `2026-11-16-payroll-scan-1`.