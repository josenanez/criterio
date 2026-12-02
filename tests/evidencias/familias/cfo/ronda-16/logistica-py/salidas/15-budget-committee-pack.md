# /criterio-budget:budget-committee-pack 

Paquete del comité con 2 puntos de decisión y 1 compromiso del comité anterior, abierto y sin evidencia. El paquete no recomienda la decisión: la toma el comité.

# Paquete del comité de presupuesto · Transportes del Chaco (sintéticos) · presupuesto 2026, corte 2026-09

**Entidad:** Transportes del Chaco (sintéticos) (88845274-8) · **Fecha de corte:** 2026-09 · **Procesado:** 2026-10-06 · **Agente:** Tomás, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `budget-committee-pack`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | La proyección al cierre del año supera lo aprobado (`forecast_over_approved`) | Tecnología · PRY-310: la proyección al cierre, la del área, es 950.400.000,00 y lo aprobado 864.000.000,00 | 86.400.000,00 | — | — | `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx` fila 7 · `2026-01/10-contabilidad/libro-mayor.xlsx` fila 12 · `2026-02/10-contabilidad/libro-mayor.xlsx` fila 12 |
| 2 | Hay gasto en una cuenta o centro de costo sin línea presupuestal (`spend_without_budget_line`) | cuenta 5135 · centro ZZZ: 8.400.000,00 en 2026-08 sin línea presupuestal | 8.400.000,00 | — | — | `2026-08/10-contabilidad/libro-mayor.xlsx` fila 18 |

## El resultado

Los puntos de decisión son las señales de arriba. Cada una lleva su cifra y su cita; quién decide lo dice el acta del comité.

| Compromiso del comité anterior | Responsable | Estado | Evidencia |
|---|---|---|---|
| Revisar el contrato de vigilancia antes del próximo comité | Administración | abierto | — |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Entidad y año presupuestal? → Transportes del Chaco (sintéticos), RUC 88845274-8, presupuesto 2026 (sugerida por la marca y presupuesto-2026/)
- ¿Versión aprobada y su acta? → Rige la más reciente de 10-aprobado/ (v2, 2026-06-30); la v1 la aprueba el acta 01 del 2026-01-20 y el acta 05 aprueba el traslado
- ¿Áreas y responsables? → Áreas del mapeo: Administración, Comercial, Tecnología, Operaciones, Personal; responsables no encontrados en los documentos
- ¿Mapeo de cuentas a líneas? → 00-referencia/mapeo-presupuesto.csv
- ¿Umbrales? → Los por omisión: desviación 10 %, comprometido 95 %, proyección vencida a 45 días
- ¿Fechas del comité? → No encontradas en los documentos; sin fechas
- ¿Fichas PMO? → estado-pmo/records (encontrada PRY-310.json)
- ¿Dónde guardo el estado? → estado-finanzas/88845274-8-transportes-del-chaco-sinteticos (ya fijado por el setup de Clara)
- ¿Acepta los términos? → Sí, José Francisco Ñáñez, 2026-10-06
- ¿Marco la carpeta? → Ya está marcada con _CRITERIO_FINANZAS.txt (2026-10-06); no se vuelve a marcar

## Fuentes

- `2026-01/10-contabilidad/libro-mayor.xlsx`
- `2026-02/10-contabilidad/libro-mayor.xlsx`
- `2026-08/10-contabilidad/libro-mayor.xlsx`
- `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx`

La corrida quedó registrada como `2026-10-06-budget-committee-pack-1`. El reporte está en `presupuesto/2026/reporte-budget-committee-pack.md` y la salida en `corridas/salida-budget-committee-pack.md`, ambos dentro de la carpeta de estado de la entidad.