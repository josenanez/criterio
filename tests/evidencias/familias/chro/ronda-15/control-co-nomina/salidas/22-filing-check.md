# /criterio-payroll:filing-check 

Periodo 2026-10 (el mes anterior a la fecha de la prueba, 2026-11-16). Los términos estaban vigentes (v1.6, aceptada en la 2.0.2), así que no registré ninguna aceptación nueva.

# La planilla contra la nómina · Cooperativa Control Sintética · periodo 2026-10

**Entidad:** Cooperativa Control Sintética (900777888) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Mercedes, versión 2.0.2 · **Comando:** `filing-check`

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

La corrida quedó registrada como `2026-11-16-filing-check-1`, con 0 hallazgos.