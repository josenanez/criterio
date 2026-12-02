# /criterio-budget:budget-wake 

Para el 2026-10-06 tocaba el barrido, la ejecución contra lo aprobado y la proyección, porque llegó contabilidad nueva de 2026-01 a 2026-08. El barrido revisó 63 documentos y no encontró ninguno nuevo, cambiado ni ilegible. No había peticiones abiertas en Rostrum.

Los dos reportes van como los escribió el motor, al corte 2026-09.

---

# Ejecución contra aprobado · Operadora de Vaca Muerta Sintética · presupuesto 2026, corte 2026-09

**Entidad:** Operadora de Vaca Muerta Sintética (30717331598) · **Fecha de corte:** 2026-09 · **Procesado:** 2026-10-06 · **Agente:** Tomás, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `variance-report`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Lo ejecutado al corte se aparta del presupuesto más del porcentaje configurado (`variance_over_threshold`) | Operaciones · Transporte: ejecutado 126.787.500,00 contra 110.250.000,00 aprobado al corte (+15,0 %) | 16.537.500,00 | — | — | `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx` fila 8 · `2026-01/10-contabilidad/libro-mayor.xlsx` fila 14 · `2026-02/10-contabilidad/libro-mayor.xlsx` fila 14 |
| 2 | Ejecutado más comprometido se acerca a lo aprobado sin holgura (`committed_near_approved`) | Administración · Mantenimiento: ejecutado más comprometido es 96,0 % de lo aprobado en el año | -3.325.000,00 | — | — | `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx` fila 3 · `2026-01/10-contabilidad/libro-mayor.xlsx` fila 4 · `2026-02/10-contabilidad/libro-mayor.xlsx` fila 4 |

## El resultado

Versión vigente: **2** (`presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx`) · periodos procesados: 2026-01, 2026-02, 2026-03, 2026-04, 2026-05, 2026-06, 2026-07, 2026-08, 2026-09

| Área | Línea | Aprobado | Al corte | Ejecutado | Comprometido | Disponible | Desviación | % |
|---|---|---|---|---|---|---|---|---|
| Operaciones | Transporte | 147.000.000,00 | 110.250.000,00 | 126.787.500,00 | 3.675.000,00 | 16.537.500,00 | 16.537.500,00 | 15,00 |
| Administración | Mantenimiento | 84.000.000,00 | 63.000.000,00 | 61.110.000,00 | 19.565.000,00 | 3.325.000,00 | -1.890.000,00 | -3,00 |
| Administración | Servicios públicos | 126.000.000,00 | 94.500.000,00 | 91.665.000,00 | 3.150.000,00 | 31.185.000,00 | -2.835.000,00 | -3,00 |
| Comercial | Eventos | 73.500.000,00 | 52.500.000,00 | 50.925.000,00 | 2.100.000,00 | 20.475.000,00 | -1.575.000,00 | -3,00 |
| Comercial | Publicidad | 157.500.000,00 | 120.750.000,00 | 117.127.500,00 | 3.675.000,00 | 36.697.500,00 | -3.622.500,00 | -3,00 |
| Tecnología | Licencias | 210.000.000,00 | 157.500.000,00 | 152.775.000,00 | 5.250.000,00 | 51.975.000,00 | -4.725.000,00 | -3,00 |
| Tecnología | PRY-310 | 252.000.000,00 | 189.000.000,00 | 183.330.000,00 | 6.300.000,00 | 62.370.000,00 | -5.670.000,00 | -3,00 |
| Personal | Nómina | 840.000.000,00 | 630.000.000,00 | 630.000.000,00 | 21.000.000,00 | 189.000.000,00 | 0,00 | 0,00 |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Cuál es la entidad y el año presupuestal? → Operadora de Vaca Muerta Sintética, CUIT 30717331598; presupuesto 2026 (de la configuración de Clara y de presupuesto-2026/)
- ¿Cuál es la versión aprobada? → La vigente es la más reciente de 10-aprobado/ (v2, 2026-06-30); la v1 la aprueba el acta 01 del 2026-01-20 y el traslado el acta 05 del 2026-06-28
- ¿Áreas y responsables? → Áreas del mapeo: Administración, Comercial, Tecnología, Operaciones, Personal; responsables no declarados en los documentos
- ¿Mapeo de cuentas a líneas? → 00-referencia/mapeo-presupuesto.csv
- ¿Umbrales? → Los del ejemplo: desviación 10 %, comprometido 95 %, proyección vencida a los 45 días (configuración, no norma)
- ¿Fechas del comité? → No hay una próxima fecha en los documentos; el último comité fue el 2026-09-10 (acta 06)
- ¿Fichas PMO? → estado-pmo/records (PRY-310.json)
- ¿Dónde guardo el estado? → estado-finanzas/30717331598-operadora-de-vaca-muerta-sintetica (el mismo de Clara)
- ¿Acepta los términos? → Sí, José Francisco Ñáñez, 2026-10-06
- ¿Marco la carpeta? → Ya estaba marcada con _CRITERIO_FINANZAS.txt desde el setup de Clara; no se vuelve a marcar

## Fuentes

- `2026-01/10-contabilidad/libro-mayor.xlsx`
- `2026-02/10-contabilidad/libro-mayor.xlsx`
- `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx`

---

# Proyección al cierre del año · Operadora de Vaca Muerta Sintética · presupuesto 2026, corte 2026-09

**Entidad:** Operadora de Vaca Muerta Sintética (30717331598) · **Fecha de corte:** 2026-09 · **Procesado:** 2026-10-06 · **Agente:** Tomás, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `forecast`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | El informe usa una versión del presupuesto distinta de la aprobada (`budget_version_mismatch`) | presupuesto-2026/30-proyecciones/proyeccion-comercial-2026-09-30.csv: Comercial · Eventos usa la versión 1 y la aprobada es la 2 | — | — | — | `presupuesto-2026/30-proyecciones/proyeccion-comercial-2026-09-30.csv` fila 3 |
| 2 | El informe usa una versión del presupuesto distinta de la aprobada (`budget_version_mismatch`) | presupuesto-2026/30-proyecciones/proyeccion-comercial-2026-09-30.csv: Comercial · Publicidad usa la versión 1 y la aprobada es la 2 | — | — | — | `presupuesto-2026/30-proyecciones/proyeccion-comercial-2026-09-30.csv` fila 2 |

## El resultado

| Área | Línea | Aprobado | Proyección del área | Al ritmo | Al plan |
|---|---|---|---|---|---|
| Administración | Mantenimiento | 84.000.000,00 | 82.320.000,00 (2026-09-30) | 81.480.000,00 | 82.110.000,00 |
| Administración | Servicios públicos | 126.000.000,00 | 123.480.000,00 (2026-09-30) | 122.220.000,00 | 123.165.000,00 |
| Comercial | Eventos | 73.500.000,00 | 72.030.000,00 (2026-09-30) | 67.900.000,00 | 71.925.000,00 |
| Comercial | Publicidad | 157.500.000,00 | 154.350.000,00 (2026-09-30) | 156.170.000,00 | 153.877.500,00 |
| Operaciones | Transporte | 147.000.000,00 | 144.060.000,00 (2026-09-30) | 169.050.000,00 | 163.537.500,00 |
| Personal | Nómina | 840.000.000,00 | 840.000.000,00 (2026-09-30) | 840.000.000,00 | 840.000.000,00 |
| Tecnología | Licencias | 210.000.000,00 | 205.800.000,00 (2026-09-30) | 203.700.000,00 | 205.275.000,00 |
| Tecnología | PRY-310 | 252.000.000,00 | 246.960.000,00 (2026-09-30) | 244.440.000,00 | 246.330.000,00 |

**Al ritmo:** el ejecutado más el mayor entre el promedio mensual por los meses que faltan y lo comprometido. **Al plan:** el ejecutado más lo que falta del aprobado según su distribución mensual.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Cuál es la entidad y el año presupuestal? → Operadora de Vaca Muerta Sintética, CUIT 30717331598; presupuesto 2026 (de la configuración de Clara y de presupuesto-2026/)
- ¿Cuál es la versión aprobada? → La vigente es la más reciente de 10-aprobado/ (v2, 2026-06-30); la v1 la aprueba el acta 01 del 2026-01-20 y el traslado el acta 05 del 2026-06-28
- ¿Áreas y responsables? → Áreas del mapeo: Administración, Comercial, Tecnología, Operaciones, Personal; responsables no declarados en los documentos
- ¿Mapeo de cuentas a líneas? → 00-referencia/mapeo-presupuesto.csv
- ¿Umbrales? → Los del ejemplo: desviación 10 %, comprometido 95 %, proyección vencida a los 45 días (configuración, no norma)
- ¿Fechas del comité? → No hay una próxima fecha en los documentos; el último comité fue el 2026-09-10 (acta 06)
- ¿Fichas PMO? → estado-pmo/records (PRY-310.json)
- ¿Dónde guardo el estado? → estado-finanzas/30717331598-operadora-de-vaca-muerta-sintetica (el mismo de Clara)
- ¿Acepta los términos? → Sí, José Francisco Ñáñez, 2026-10-06
- ¿Marco la carpeta? → Ya estaba marcada con _CRITERIO_FINANZAS.txt desde el setup de Clara; no se vuelve a marcar

## Fuentes

- `presupuesto-2026/30-proyecciones/proyeccion-comercial-2026-09-30.csv`

---

Registré cuatro corridas, todas con el caso 2026-09: `budget-scan-2`, `variance-report-2`, `forecast-2` y `budget-wake-1`. Lo que se mostró arriba quedó en `<espacio>/estado-finanzas/30717331598-operadora-de-vaca-muerta-sintetica/corridas/salida-budget-wake.md`.