# /criterio-budget:capex-check 

# La inversión · Banco Andino · presupuesto 2026, corte 2026-09

Los términos estaban vigentes (versión 1.6, aceptación registrada en 2.0.0), así que no tuve que registrar la aceptación. El reporte lo calculó el motor con `--today 2026-10-06`. El corte es 2026-09, porque los documentos de compromisos y proyecciones están fechados al 30-09.

## Lo que hay que atender

| # | Señal | Qué | Monto |
|---|---|---|---|
| 1 | Ejecuta sin valor aprobado (`capex_without_approval`) | INV-04 ejecutó 60.000.000,00 y no tiene valor aprobado ni acta que lo apruebe. Fila 5 de `inversion-2026.csv`. | 60.000.000,00 |
| 2 | Ejecutó más de lo aprobado, sin acta (`capex_over_approved`) | INV-01 ejecutó 910.000.000,00 sobre 800.000.000,00 aprobados, sin acta que apruebe la diferencia. Fila 2 de `inversion-2026.csv`. | 110.000.000,00 |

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

- **Versión aprobada:** la vigente es la más reciente de `10-aprobado/` (v2, 2026-06-30). El acta 01 aprueba la versión 1 y el acta 05 el traslado de Publicidad a Eventos.
- **Fechas del comité de presupuesto:** no aparecen en los documentos, así que `committee_dates` queda vacío.

## Fuentes

- `presupuesto-2026/50-inversion/inversion-2026.csv`

La corrida quedó registrada como `2026-10-06-capex-check-1`, con la salida guardada en `corridas/salida-capex-check.md`.