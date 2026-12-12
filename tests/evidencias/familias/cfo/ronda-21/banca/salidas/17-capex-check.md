# /criterio-budget:capex-check 

Los términos (versión 1.6) ya estaban vigentes y aceptados a nombre de José Francisco Ñáñez el 2026-10-06, así que no hizo falta registrarlos de nuevo.

# La inversión · Banco Andino · presupuesto 2026, corte 2026-09

**Entidad:** Banco Andino (900123456) · **Fecha de corte:** 2026-09 · **Procesado:** 2026-10-06 · **Agente:** Tomás, versión 2.2.0 · **Aprueba:** Contralor · **Comando:** `capex-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un proyecto de inversión ejecuta sin valor aprobado (`capex_without_approval`) | INV-04: ejecutó 60.000.000,00 y no tiene un valor aprobado ni un acta que lo apruebe | 60.000.000,00 | — | — | `presupuesto-2026/50-inversion/inversion-2026.csv` fila 5 |
| 2 | Un proyecto de inversión ejecutó más de lo aprobado, sin acta (`capex_over_approved`) | INV-01: ejecutó 910.000.000,00 sobre 800.000.000,00 aprobados, sin un acta que apruebe la diferencia | 110.000.000,00 | — | — | `presupuesto-2026/50-inversion/inversion-2026.csv` fila 2 |

## El resultado

| Proyecto | Nombre | Aprobado | Ejecutado | Disponible | Acta adicional |
|---|---|---|---|---|---|
| INV-01 | Renovación de la plataforma | 800.000.000,00 | 910.000.000,00 | -110.000.000,00 | — |
| INV-02 | Adecuación de oficinas | 300.000.000,00 | 345.000.000,00 | -45.000.000,00 | `presupuesto-2026/40-actas/acta-05-traslado.md` |
| INV-03 | Equipos de cómputo | 150.000.000,00 | 90.000.000,00 | 60.000.000,00 | — |
| INV-04 | Licencias de analítica | — | 60.000.000,00 | — | — |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Cuál es la versión aprobada? → La más reciente de 10-aprobado (v2, 2026-06-30), que viene del traslado del acta 05; la v1 la aprueba el acta 01.

## Fuentes

- `presupuesto-2026/50-inversion/inversion-2026.csv`

La salida quedó guardada en `estado-finanzas/900123456-banco-andino/corridas/salida-capex-check.md`. La corrida quedó registrada como `2026-10-06-capex-check-1`.