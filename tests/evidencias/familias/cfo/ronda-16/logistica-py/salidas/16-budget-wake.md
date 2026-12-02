# /criterio-budget:budget-wake 

Hoy (2026-10-06) tocaba trabajar porque llegó contabilidad nueva de 2026-01 a 2026-08. El barrido no encontró documentos nuevos, cambiados ni ilegibles. Hay dos cosas que atender: un gasto de la cuenta 5135 en el centro de costo ZZZ que no tiene línea presupuestal, y la proyección de Tecnología para PRY-310, que supera lo aprobado.

# Ejecución contra aprobado · Transportes del Chaco (sintéticos) · presupuesto 2026, corte 2026-09

**Entidad:** Transportes del Chaco (sintéticos) (88845274-8) · **Fecha de corte:** 2026-09 · **Procesado:** 2026-10-06 · **Agente:** Tomás, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `variance-report`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Hay gasto en una cuenta o centro de costo sin línea presupuestal (`spend_without_budget_line`) | cuenta 5135 · centro ZZZ: 8.400.000,00 en 2026-08 sin línea presupuestal | 8.400.000,00 | — | — | `2026-08/10-contabilidad/libro-mayor.xlsx` fila 18 |

## El resultado

Versión vigente: **2** (`presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx`) · periodos procesados: 2026-01, 2026-02, 2026-03, 2026-04, 2026-05, 2026-06, 2026-07, 2026-08, 2026-09

| Área | Línea | Aprobado | Al corte | Ejecutado | Comprometido | Disponible | Desviación | % |
|---|---|---|---|---|---|---|---|---|
| Administración | Mantenimiento | 288.000.000,00 | 216.000.000,00 | 209.520.000,00 | 7.200.000,00 | 71.280.000,00 | -6.480.000,00 | -3,00 |
| Administración | Servicios públicos | 432.000.000,00 | 324.000.000,00 | 314.280.000,00 | 10.800.000,00 | 106.920.000,00 | -9.720.000,00 | -3,00 |
| Comercial | Eventos | 252.000.000,00 | 180.000.000,00 | 174.600.000,00 | 7.200.000,00 | 70.200.000,00 | -5.400.000,00 | -3,00 |
| Comercial | Publicidad | 540.000.000,00 | 414.000.000,00 | 401.580.000,00 | 12.600.000,00 | 125.820.000,00 | -12.420.000,00 | -3,00 |
| Operaciones | Transporte | 504.000.000,00 | 378.000.000,00 | 366.660.000,00 | 12.600.000,00 | 124.740.000,00 | -11.340.000,00 | -3,00 |
| Tecnología | Licencias | 720.000.000,00 | 540.000.000,00 | 523.800.000,00 | 18.000.000,00 | 178.200.000,00 | -16.200.000,00 | -3,00 |
| Tecnología | PRY-310 | 864.000.000,00 | 648.000.000,00 | 628.560.000,00 | 21.600.000,00 | 213.840.000,00 | -19.440.000,00 | -3,00 |
| Personal | Nómina | 2.880.000.000,00 | 2.160.000.000,00 | 2.160.000.000,00 | 72.000.000,00 | 648.000.000,00 | 0,00 | 0,00 |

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

- `2026-08/10-contabilidad/libro-mayor.xlsx`

---

# Proyección al cierre del año · Transportes del Chaco (sintéticos) · presupuesto 2026, corte 2026-09

**Entidad:** Transportes del Chaco (sintéticos) (88845274-8) · **Fecha de corte:** 2026-09 · **Procesado:** 2026-10-06 · **Agente:** Tomás, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `forecast`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | La proyección al cierre del año supera lo aprobado (`forecast_over_approved`) | Tecnología · PRY-310: la proyección al cierre, la del área, es 950.400.000,00 y lo aprobado 864.000.000,00 | 86.400.000,00 | — | — | `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx` fila 7 · `2026-01/10-contabilidad/libro-mayor.xlsx` fila 12 · `2026-02/10-contabilidad/libro-mayor.xlsx` fila 12 |

## El resultado

| Área | Línea | Aprobado | Proyección del área | Al ritmo | Al plan |
|---|---|---|---|---|---|
| Administración | Mantenimiento | 288.000.000,00 | 282.240.000,00 (2026-09-30) | 279.360.000,00 | 281.520.000,00 |
| Administración | Servicios públicos | 432.000.000,00 | 423.360.000,00 (2026-09-30) | 419.040.000,00 | 422.280.000,00 |
| Comercial | Eventos | 252.000.000,00 | 246.960.000,00 (2026-09-30) | 232.800.000,00 | 246.600.000,00 |
| Comercial | Publicidad | 540.000.000,00 | 529.200.000,00 (2026-09-30) | 535.440.000,00 | 527.580.000,00 |
| Operaciones | Transporte | 504.000.000,00 | 493.920.000,00 (2026-09-30) | 488.880.000,00 | 492.660.000,00 |
| Personal | Nómina | 2.880.000.000,00 | 2.880.000.000,00 (2026-09-30) | 2.880.000.000,00 | 2.880.000.000,00 |
| Tecnología | Licencias | 720.000.000,00 | 705.600.000,00 (2026-09-30) | 698.400.000,00 | 703.800.000,00 |
| Tecnología | PRY-310 | 864.000.000,00 | 950.400.000,00 (2026-09-30) | 838.080.000,00 | 844.560.000,00 |

**Al ritmo:** el ejecutado más el mayor entre el promedio mensual por los meses que faltan y lo comprometido. **Al plan:** el ejecutado más lo que falta del aprobado según su distribución mensual.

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
- `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx`

---

Las corridas quedaron registradas con el caso 2026-09: `budget-scan`, `variance-report`, `forecast` y `budget-wake`. Lo que se mostró quedó guardado en `<espacio>/estado-finanzas/88845274-8-transportes-del-chaco-sinteticos/corridas/salida-budget-wake.md`.