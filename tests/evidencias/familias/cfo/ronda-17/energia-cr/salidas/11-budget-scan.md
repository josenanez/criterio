# /criterio-budget:budget-scan 

Sin archivos nuevos, cambiados ni borrados desde la corrida anterior; las tres actas ya estaban en la ficha. Corte 2026-09, el último periodo con contabilidad.

# Qué cambió en el presupuesto · Generadora Eólica de Guanacaste (sintética) · presupuesto 2026, corte 2026-09

**Entidad:** Generadora Eólica de Guanacaste (sintética) (3101778341) · **Fecha de corte:** 2026-09 · **Procesado:** 2026-10-06 · **Agente:** Tomás, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `budget-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Lo ejecutado al corte se aparta del presupuesto más del porcentaje configurado (`variance_over_threshold`) | Operaciones · Transporte: ejecutado 35.086.500,00 contra 30.510.000,00 aprobado al corte (+15,0 %) | 4.576.500,00 | — | — | `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx` fila 8 · `2026-01/10-contabilidad/libro-mayor.csv` fila 14 · `2026-02/10-contabilidad/libro-mayor.csv` fila 14 |
| 2 | Un traslado o una modificación no tiene el acta que lo aprueba (`transfer_without_approval`) | Operaciones · Transporte: cambió 4.320.000,00 entre la versión 1 y la 2 sin acta que lo apruebe | 4.320.000,00 | — | — | `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx` · `presupuesto-2026/10-aprobado/presupuesto-2026-v1-2026-01-15.xlsx` |
| 3 | Un traslado o una modificación no tiene el acta que lo aprueba (`transfer_without_approval`) | Tecnología · Licencias: cambió -4.320.000,00 entre la versión 1 y la 2 sin acta que lo apruebe | -4.320.000,00 | — | — | `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx` · `presupuesto-2026/10-aprobado/presupuesto-2026-v1-2026-01-15.xlsx` |
| 4 | La proyección del área no se actualizó en los días configurados (`forecast_stale`) | Operaciones · Transporte: la proyección del área es del 2026-07-15, hace 83 días | — | — | 83 | `presupuesto-2026/30-proyecciones/proyeccion-operaciones-2026-07-15.csv` fila 2 |

## El resultado

Este comando no tiene un resultado propio: lo que encontró está arriba, y cada revisión tiene su comando.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿La entidad y el año presupuestal? → Generadora Eólica de Guanacaste (sintética), cédula jurídica 3101778341; presupuesto 2026 (sugerida desde la marca de la carpeta y presupuesto-2026/)
- ¿La versión aprobada y su acta? → Rige la más reciente de 10-aprobado/, la v2 del 2026-06-30, que nace del traslado del acta 05; la v1 la aprueba el acta 01 del 2026-01-20 (sugerida)
- ¿Las áreas y su responsable? → Administración, Comercial, Tecnología, Operaciones y Personal, según el mapeo; ningún documento nombra responsables: no encontrado (sugerida)
- ¿El mapeo de cuentas a líneas? → 00-referencia/mapeo-presupuesto.csv (sugerida)
- ¿Los umbrales? → Desviación 10 %, comprometido 95 %, proyección vencida a los 45 días, los del ejemplo; son configuración, no norma (sugerida)
- ¿Las fechas del comité de presupuesto? → Ninguna fecha futura en los documentos; el último comité fue el 2026-09-10 (acta 06): sin fechas (sugerida)
- ¿Dónde están las fichas PMO? → estado-pmo/records, con PRY-310.json, que cruza con la línea Tecnología · PRY-310 (sugerida)
- ¿Dónde guardo lo que voy encontrando? → estado-finanzas/3101778341-generadora-eolica-de-guanacaste-sintetica, el mismo estado que ya usa Clara (sugerida)
- ¿Acepta los términos? → Sí, José Francisco Ñáñez, 2026-10-06
- ¿Dejo la marca en la carpeta? → Ya está marcada desde el 2026-10-06; no se vuelve a marcar

## Fuentes

- `2026-01/10-contabilidad/libro-mayor.csv`
- `2026-02/10-contabilidad/libro-mayor.csv`
- `presupuesto-2026/10-aprobado/presupuesto-2026-v1-2026-01-15.xlsx`
- `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx`
- `presupuesto-2026/30-proyecciones/proyeccion-operaciones-2026-07-15.csv`