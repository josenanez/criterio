# /criterio-roles:salary-check 

Los términos estaban vigentes (versión 1.6, aceptada con la 1.8.0), así que no hizo falta registrar la aceptación de José Francisco Ñáñez.

# Las bandas salariales · Tiendas del Bajío Sintéticas · periodo 2026-11

**Entidad:** Tiendas del Bajío Sintéticas (TBA110315K21) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Norma, versión 1.8.0 · **Comando:** `salary-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un perfil con personas no tiene banda salarial (`profile_without_band`) | PT-04: 3 personas en un perfil sin banda salarial | — | — | — | `70-compensacion/salarios.csv` filas 11, 12 y 13 |

## El resultado

| Persona | Perfil | Salario | Mínimo | Máximo | En la banda |
|---|---|---|---|---|---|
| E-01 | PT-01 | 26,250.00 | 25,000.00 | 37,500.00 | sí |
| E-02 | PT-01 | 28,750.00 | 25,000.00 | 37,500.00 | sí |
| E-03 | PT-01 | 31,250.00 | 25,000.00 | 37,500.00 | sí |
| E-04 | PT-02 | 34,125.00 | 32,500.00 | 48,750.00 | sí |
| E-05 | PT-02 | 37,375.00 | 32,500.00 | 48,750.00 | sí |
| E-06 | PT-02 | 40,625.00 | 32,500.00 | 48,750.00 | sí |
| E-07 | PT-03 | 42,000.00 | 40,000.00 | 60,000.00 | sí |
| E-08 | PT-03 | 46,000.00 | 40,000.00 | 60,000.00 | sí |
| E-09 | PT-03 | 59,200.00 | 40,000.00 | 60,000.00 | sí |
| E-10 | PT-04 | 49,875.00 | — | — | — |
| E-11 | PT-04 | 54,625.00 | — | — | — |
| E-12 | PT-04 | 59,375.00 | — | — | — |

Cada persona por su código: la equidad se mide entre quienes tienen el mismo perfil, nunca por un dato personal. La decisión es de la persona.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `70-compensacion/salarios.csv`

La corrida quedó registrada como `2026-11-16-salary-check-1`. La salida completa está en `estado-talento/tba110315k21-tiendas-del-bajio-sinteticas/corridas/salida-salary-check.md`.