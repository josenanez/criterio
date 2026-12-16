# /criterio-payroll:payroll-check 

Corrí el periodo 2026-06, el único con nómina en `80-nomina`. El argumento no traía periodo. Mi primer intento fue con 2026-10 y no tenía nómina, así que no vale. Los términos ya estaban vigentes y no hubo que registrar aceptación.

# La nómina contra la ley · Cooperativa Control Sintética · periodo 2026-06

**Entidad:** Cooperativa Control Sintética (900777888) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Mercedes, versión 2.0.2 · **Comando:** `payroll-check`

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

---
La corrida quedó registrada como `2026-11-16-payroll-check-1`, con 0 hallazgos.

Dos efectos secundarios de mi primer intento con 2026-10:
- Dejó una carpeta `resultados.json` en `estado-talento/…/nomina/2026-10/`. Ese resultado no corresponde a una nómina real, así que conviene ignorarlo o borrarlo.
- Ese cálculo mostró 12 señales (11 de provisión de prestaciones por debajo y 1 de recargo de horas extra). No son de este comando y no las verifiqué contra la nómina de ese periodo.