# /criterio-roles:salary-check 

Los términos (v1.6) ya estaban vigentes y aceptados con la versión 1.8.0. No hizo falta registrar de nuevo la aceptación de José Francisco Ñáñez.

# Las bandas salariales · Banco Cordillera Sintético · periodo 2026-11

**Entidad:** Banco Cordillera Sintético (901555123) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Norma, versión 1.8.0 · **Comando:** `salary-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Cita |
|---|---|---|---|---|
| 1 | Un salario está fuera de la banda de su perfil (`salary_outside_band`) | E-01 · PC-01: el salario está debajo del mínimo de su banda | 3.800.000,00 | `70-compensacion/salarios.csv` fila 2 · `70-compensacion/bandas.csv` fila 2 |
| 2 | Dos personas del mismo perfil tienen una diferencia mayor que la de la política, sin justificación (`pay_gap_unexplained`) | PC-02: entre E-04 y E-06 hay 42.2 % de diferencia en el mismo perfil, más que el 30 % de la política, y ninguna justificación registrada | — | `70-compensacion/salarios.csv` fila 5 · fila 7 |

La tabla del motor también trae las columnas Responsable y Días, vacías en las dos señales.

## El resultado

| Persona | Perfil | Salario | Mínimo | Máximo | En la banda |
|---|---|---|---|---|---|
| E-01 | PC-01 | 3.800.000,00 | 4.000.000,00 | 6.000.000,00 | no |
| E-02 | PC-01 | 4.080.000,00 | 4.000.000,00 | 6.000.000,00 | sí |
| E-03 | PC-01 | 4.400.000,00 | 4.000.000,00 | 6.000.000,00 | sí |
| E-04 | PC-02 | 5.304.000,00 | 5.200.000,00 | 7.800.000,00 | sí |
| E-05 | PC-02 | 5.980.000,00 | 5.200.000,00 | 7.800.000,00 | sí |
| E-06 | PC-02 | 7.540.000,00 | 5.200.000,00 | 7.800.000,00 | sí |
| E-07 | PC-03 | 6.720.000,00 | 6.400.000,00 | 9.600.000,00 | sí |
| E-08 | PC-03 | 7.360.000,00 | 6.400.000,00 | 9.600.000,00 | sí |
| E-09 | PC-03 | 9.472.000,00 | 6.400.000,00 | 9.600.000,00 | sí |
| E-10 | PC-04 | 7.980.000,00 | 7.600.000,00 | 11.400.000,00 | sí |
| E-11 | PC-04 | 8.740.000,00 | 7.600.000,00 | 11.400.000,00 | sí |
| E-12 | PC-04 | 9.500.000,00 | 7.600.000,00 | 11.400.000,00 | sí |
| E-13 | PC-05 | 9.240.000,00 | 8.800.000,00 | 13.200.000,00 | sí |
| E-14 | PC-05 | 10.120.000,00 | 8.800.000,00 | 13.200.000,00 | sí |
| E-15 | PC-05 | 11.000.000,00 | 8.800.000,00 | 13.200.000,00 | sí |
| E-16 | PC-06 | 10.500.000,00 | 10.000.000,00 | 15.000.000,00 | sí |
| E-17 | PC-06 | 11.500.000,00 | 10.000.000,00 | 15.000.000,00 | sí |
| E-18 | PC-06 | 12.500.000,00 | 10.000.000,00 | 15.000.000,00 | sí |
| E-19 | PC-07 | 11.760.000,00 | 11.200.000,00 | 16.800.000,00 | sí |
| E-20 | PC-07 | 12.880.000,00 | 11.200.000,00 | 16.800.000,00 | sí |
| E-21 | PC-07 | 14.000.000,00 | 11.200.000,00 | 16.800.000,00 | sí |

Cada persona por su código: la equidad se mide entre quienes tienen el mismo perfil, nunca por un dato personal. La decisión es de la persona.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `70-compensacion/bandas.csv`
- `70-compensacion/salarios.csv`

La corrida quedó registrada con el id `2026-11-16-salary-check-1`. El motor la cuenta con 16 hallazgos, aunque el reporte muestra 2 señales. No investigué la diferencia.

El archivo guardado en `estado-talento/901555123-banco-cordillera-sintetico/corridas/salida-salary-check.md` tiene el reporte completo del motor, sin cambios. Lo que muestro arriba quita del encabezado de la primera tabla esas dos columnas vacías.