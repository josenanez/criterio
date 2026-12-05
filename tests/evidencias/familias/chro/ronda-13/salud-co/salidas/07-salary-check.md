# /criterio-roles:salary-check 

Los términos estaban vigentes (versión 1.6, aceptada en 1.8.0), así que no hizo falta registrar una aceptación nueva. Todo se corrió con `--today 2026-11-16`.

# Las bandas salariales · Clínica Altos del Valle Sintética · periodo 2026-11

**Entidad:** Clínica Altos del Valle Sintética (900888321) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Norma, versión 1.8.0 · **Comando:** `salary-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Dos personas del mismo perfil tienen una diferencia mayor que la de la política, sin justificación (`pay_gap_unexplained`) | PS-02: entre E-04 y E-06 hay 42.2 % de diferencia en el mismo perfil, más que el 30 % de la política, y ninguna justificación registrada | — | — | — | `70-compensacion/salarios.csv` fila 5 · `70-compensacion/salarios.csv` fila 7 |

## El resultado

| Persona | Perfil | Salario | Mínimo | Máximo | En la banda |
|---|---|---|---|---|---|
| E-01 | PS-01 | 4.200.000,00 | 4.000.000,00 | 6.000.000,00 | sí |
| E-02 | PS-01 | 4.600.000,00 | 4.000.000,00 | 6.000.000,00 | sí |
| E-03 | PS-01 | 5.000.000,00 | 4.000.000,00 | 6.000.000,00 | sí |
| E-04 | PS-02 | 5.304.000,00 | 5.200.000,00 | 7.800.000,00 | sí |
| E-05 | PS-02 | 5.980.000,00 | 5.200.000,00 | 7.800.000,00 | sí |
| E-06 | PS-02 | 7.540.000,00 | 5.200.000,00 | 7.800.000,00 | sí |
| E-07 | PS-04 | 7.980.000,00 | 7.600.000,00 | 11.400.000,00 | sí |
| E-08 | PS-04 | 8.740.000,00 | 7.600.000,00 | 11.400.000,00 | sí |
| E-09 | PS-04 | 9.500.000,00 | 7.600.000,00 | 11.400.000,00 | sí |
| E-10 | PS-05 | 9.240.000,00 | 8.800.000,00 | 13.200.000,00 | sí |
| E-11 | PS-05 | 10.120.000,00 | 8.800.000,00 | 13.200.000,00 | sí |
| E-12 | PS-05 | 11.000.000,00 | 8.800.000,00 | 13.200.000,00 | sí |
| E-13 | PS-06 | 10.500.000,00 | 10.000.000,00 | 15.000.000,00 | sí |
| E-14 | PS-06 | 11.500.000,00 | 10.000.000,00 | 15.000.000,00 | sí |
| E-15 | PS-06 | 12.500.000,00 | 10.000.000,00 | 15.000.000,00 | sí |
| E-16 | PS-07 | 11.760.000,00 | 11.200.000,00 | 16.800.000,00 | sí |
| E-17 | PS-07 | 12.880.000,00 | 11.200.000,00 | 16.800.000,00 | sí |
| E-18 | PS-07 | 14.000.000,00 | 11.200.000,00 | 16.800.000,00 | sí |

Cada persona por su código: la equidad se mide entre quienes tienen el mismo perfil, nunca por un dato personal. La decisión es de la persona.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `70-compensacion/salarios.csv`

La corrida quedó registrada como `2026-11-16-salary-check-1`, y lo que ves arriba se guardó entero en `.criterio/perfiles/900888321/corridas/salida-salary-check.md`.

El motor reportó 15 hallazgos al registrar la corrida, pero el reporte solo muestra una señal abierta. No sé qué cuenta como hallazgo en esa cifra. Si necesitas la diferencia, hay que revisarla en el motor.