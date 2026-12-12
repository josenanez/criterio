# /criterio-budget:budget-committee-pack 

Los términos están vigentes y quedaron registrados a nombre de José Francisco Ñáñez (2026-10-06). El compromiso del comité anterior (acta 06, 2026-09-10) ya estaba en la ficha como abierto. No hay ningún documento que pruebe que se cumplió.

El paquete presenta los puntos con su cifra y su cita. La decisión es del comité.

# Paquete del comité de presupuesto · Banco Andino · presupuesto 2026, corte 2026-09

**Entidad:** Banco Andino (900123456) · **Fecha de corte:** 2026-09 · **Procesado:** 2026-10-06 · **Agente:** Tomás, versión 2.2.0 · **Aprueba:** Contralor · **Comando:** `budget-committee-pack`

## Lo que hay que atender

| # | Señal | Qué | Monto | Cita |
|---|---|---|---|---|
| 1 | Proyecto de inversión sin valor aprobado (`capex_without_approval`) | INV-04: ejecutó 60.000.000,00 y no tiene valor aprobado ni acta que lo apruebe | 60.000.000,00 | `presupuesto-2026/50-inversion/inversion-2026.csv` fila 5 |
| 2 | El área se reporta dentro y los números no lo sostienen (`declared_vs_evidence`) | Administración se reporta dentro del presupuesto y 1 línea no lo sostiene: Servicios públicos | 4.050.000,00 | `presupuesto-2026/30-proyecciones/correo-administracion.md` |
| 3 | Proyecto de inversión por encima de lo aprobado, sin acta (`capex_over_approved`) | INV-01: ejecutó 910.000.000,00 sobre 800.000.000,00 aprobados, sin acta que apruebe la diferencia | 110.000.000,00 | `presupuesto-2026/50-inversion/inversion-2026.csv` fila 2 |
| 4 | Traslado sin acta (`transfer_without_approval`) | Operaciones · Transporte: cambió 4.800.000,00 entre la v1 y la v2 sin acta | 4.800.000,00 | `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.csv` · `…v1-2026-01-15.csv` |
| 5 | Traslado sin acta (`transfer_without_approval`) | Tecnología · Licencias: cambió -4.800.000,00 entre la v1 y la v2 sin acta | -4.800.000,00 | `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.csv` · `…v1-2026-01-15.csv` |
| 6 | Ejecutado fuera del porcentaje configurado (`variance_over_threshold`) | Administración · Servicios públicos: ejecutado 31.050.000,00 contra 27.000.000,00 aprobado al corte (+15,0 %) | 4.050.000,00 | `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.csv` fila 2 · `2026-01/10-contabilidad/libro-mayor.csv` fila 2 · `2026-02/10-contabilidad/libro-mayor.csv` fila 2 |
| 7 | La ficha del proyecto no coincide con lo asignado al área (`project_budget_mismatch`) | PRY-310: la ficha dice 64.800.000,00 y el área tiene asignado 72.000.000,00 | -7.200.000,00 | `PRY-310.json` · `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.csv` fila 7 |

## El resultado

Los puntos de decisión son las señales de arriba. Cada una lleva su cifra y su cita. Quién decide lo dice el acta del comité.

| Compromiso del comité anterior | Responsable | Estado | Evidencia |
|---|---|---|---|
| Revisar el contrato de vigilancia | Administración | abierto | — |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Cuál es la versión aprobada? → La más reciente de 10-aprobado (v2, 2026-06-30), que viene del traslado del acta 05. La v1 la aprueba el acta 01.

## Fuentes

Libros mayores de 2026-01 y 2026-02, `PRY-310.json`, los presupuestos v1 y v2, el correo de Administración y `inversion-2026.csv`.

---
Dejé lo que mostré en `estado-finanzas/900123456-banco-andino/corridas/salida-budget-committee-pack.md`. La corrida quedó registrada como `2026-10-06-budget-committee-pack-1`, con 7 hallazgos. El informe completo, con la columna de responsable y la de días, está en `estado-finanzas/900123456-banco-andino/presupuesto/2026/reporte-budget-committee-pack.md`.