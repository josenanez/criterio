# /criterio-budget:budget-committee-pack 

Paquete del comité al corte 2026-09: cuatro puntos de decisión y un compromiso del comité anterior que sigue abierto, sin evidencia. El paquete no recomienda nada: la decisión es del comité y la aprueba Sofía León.

Los términos (v1.6) ya estaban vigentes y aceptados por José Francisco Ñáñez el 2026-10-06, así que no hubo que registrarlos de nuevo.

# Paquete del comité de presupuesto · Generadora Eólica de Guanacaste (sintética) · presupuesto 2026, corte 2026-09

**Entidad:** Generadora Eólica de Guanacaste (sintética) (3101778341) · **Fecha de corte:** 2026-09 · **Procesado:** 2026-10-06 · **Agente:** Tomás, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `budget-committee-pack`

## Lo que hay que atender

| # | Señal | Qué | Monto | Días | Cita |
|---|---|---|---|---|---|
| 1 | Ejecutado se aparta del presupuesto más del umbral (`variance_over_threshold`) | Operaciones · Transporte: ejecutado 35.086.500,00 contra 30.510.000,00 aprobado al corte (+15,0 %) | 4.576.500,00 | — | `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx` fila 8 · `2026-01/10-contabilidad/libro-mayor.csv` fila 14 · `2026-02/10-contabilidad/libro-mayor.csv` fila 14 |
| 2 | Traslado o modificación sin acta que lo apruebe (`transfer_without_approval`) | Operaciones · Transporte: cambió 4.320.000,00 entre la versión 1 y la 2 sin acta | 4.320.000,00 | — | `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx` · `…v1-2026-01-15.xlsx` |
| 3 | Traslado o modificación sin acta que lo apruebe (`transfer_without_approval`) | Tecnología · Licencias: cambió -4.320.000,00 entre la versión 1 y la 2 sin acta | -4.320.000,00 | — | `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx` · `…v1-2026-01-15.xlsx` |
| 4 | Proyección del área no actualizada en los días configurados (`forecast_stale`) | Operaciones · Transporte: la proyección del área es del 2026-07-15, hace 83 días | — | 83 | `presupuesto-2026/30-proyecciones/proyeccion-operaciones-2026-07-15.csv` fila 2 |

## El resultado

Los puntos de decisión son las señales de arriba. Cada una lleva su cifra y su cita; quién decide lo dice el acta del comité.

| Compromiso del comité anterior | Responsable | Estado | Evidencia |
|---|---|---|---|
| Administración revisa el contrato de vigilancia antes del próximo comité | Administración | abierto | — |

El compromiso viene del acta 06 del 2026-09-10 y ya estaba registrado en la ficha. Busqué la palabra "vigilancia" en todos los documentos y ninguno prueba la revisión.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Las diez respuestas ya registradas en la ficha (entidad y año, versión aprobada, áreas, mapeo, umbrales, fechas del comité, fichas PMO, estado, términos, marca de carpeta), todas sugeridas desde los documentos. La lista completa está en el reporte.

## Fuentes

- `2026-01/10-contabilidad/libro-mayor.csv`
- `2026-02/10-contabilidad/libro-mayor.csv`
- `presupuesto-2026/10-aprobado/presupuesto-2026-v1-2026-01-15.xlsx`
- `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx`
- `presupuesto-2026/30-proyecciones/proyeccion-operaciones-2026-07-15.csv`

El reporte completo queda en `estado-finanzas/3101778341-generadora-eolica-de-guanacaste-sintetica/presupuesto/2026/reporte-budget-committee-pack.md`. Registré la corrida como `2026-10-06-budget-committee-pack-1`, con 4 hallazgos. La salida entera está en `corridas/salida-budget-committee-pack.md`.

Dos cosas que no pude resolver con los documentos:
- **Acta 05 y los puntos 2 y 3:** el acta 05 aprueba un traslado de Comercial (Publicidad a Eventos) por 2.700.000,00. Los cambios de Operaciones · Transporte y Tecnología · Licencias entre la v1 y la v2 no tienen acta.
- **Responsables:** ningún documento nombra a los de cada área, así que la columna de responsable quedó vacía.