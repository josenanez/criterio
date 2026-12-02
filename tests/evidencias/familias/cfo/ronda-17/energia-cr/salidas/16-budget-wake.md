# /criterio-budget:budget-wake 

Hoy tocaba el barrido del presupuesto, el informe de ejecución y la proyección. El barrido no encontró nada nuevo, cambiado ni ilegible en la carpeta. Hay dos cosas que atender, las dos en Operaciones · Transporte: lo ejecutado supera el umbral de desviación y la proyección del área está vencida.

# Ejecución contra aprobado · Generadora Eólica de Guanacaste (sintética) · presupuesto 2026, corte 2026-09

**Entidad:** Generadora Eólica de Guanacaste (sintética) (3101778341) · **Fecha de corte:** 2026-09 · **Procesado:** 2026-10-06 · **Agente:** Tomás, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `variance-report`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Lo ejecutado al corte se aparta del presupuesto más del porcentaje configurado (`variance_over_threshold`) | Operaciones · Transporte: ejecutado 35.086.500,00 contra 30.510.000,00 aprobado al corte (+15,0 %) | 4.576.500,00 | — | — | `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx` fila 8 · `2026-01/10-contabilidad/libro-mayor.csv` fila 14 · `2026-02/10-contabilidad/libro-mayor.csv` fila 14 |

## El resultado

Versión vigente: **2** (`presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx`) · periodos procesados: 2026-01, 2026-02, 2026-03, 2026-04, 2026-05, 2026-06, 2026-07, 2026-08, 2026-09

| Área | Línea | Aprobado | Al corte | Ejecutado | Comprometido | Disponible | Desviación | % |
|---|---|---|---|---|---|---|---|---|
| Operaciones | Transporte | 42.120.000,00 | 30.510.000,00 | 35.086.500,00 | 1.161.000,00 | 5.872.500,00 | 4.576.500,00 | 15,00 |
| Administración | Mantenimiento | 21.600.000,00 | 16.200.000,00 | 15.714.000,00 | 540.000,00 | 5.346.000,00 | -486.000,00 | -3,00 |
| Administración | Servicios públicos | 32.400.000,00 | 24.300.000,00 | 23.571.000,00 | 810.000,00 | 8.019.000,00 | -729.000,00 | -3,00 |
| Comercial | Eventos | 18.900.000,00 | 13.500.000,00 | 13.095.000,00 | 540.000,00 | 5.265.000,00 | -405.000,00 | -3,00 |
| Comercial | Publicidad | 40.500.000,00 | 31.050.000,00 | 30.118.500,00 | 945.000,00 | 9.436.500,00 | -931.500,00 | -3,00 |
| Tecnología | Licencias | 49.680.000,00 | 38.340.000,00 | 37.189.800,00 | 1.134.000,00 | 11.356.200,00 | -1.150.200,00 | -3,00 |
| Tecnología | PRY-310 | 64.800.000,00 | 48.600.000,00 | 47.142.000,00 | 1.620.000,00 | 16.038.000,00 | -1.458.000,00 | -3,00 |
| Personal | Nómina | 216.000.000,00 | 162.000.000,00 | 162.000.000,00 | 5.400.000,00 | 48.600.000,00 | 0,00 | 0,00 |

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
- `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx`

---

# Proyección al cierre del año · Generadora Eólica de Guanacaste (sintética) · presupuesto 2026, corte 2026-09

**Entidad:** Generadora Eólica de Guanacaste (sintética) (3101778341) · **Fecha de corte:** 2026-09 · **Procesado:** 2026-10-06 · **Agente:** Tomás, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `forecast`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | La proyección del área no se actualizó en los días configurados (`forecast_stale`) | Operaciones · Transporte: la proyección del área es del 2026-07-15, hace 83 días | — | — | 83 | `presupuesto-2026/30-proyecciones/proyeccion-operaciones-2026-07-15.csv` fila 2 |

## El resultado

| Área | Línea | Aprobado | Proyección del área | Al ritmo | Al plan |
|---|---|---|---|---|---|
| Administración | Mantenimiento | 21.600.000,00 | 21.168.000,00 (2026-09-30) | 20.952.000,00 | 21.114.000,00 |
| Administración | Servicios públicos | 32.400.000,00 | 31.752.000,00 (2026-09-30) | 31.428.000,00 | 31.671.000,00 |
| Comercial | Eventos | 18.900.000,00 | 18.522.000,00 (2026-09-30) | 17.460.000,00 | 18.495.000,00 |
| Comercial | Publicidad | 40.500.000,00 | 39.690.000,00 (2026-09-30) | 40.158.000,00 | 39.568.500,00 |
| Operaciones | Transporte | 42.120.000,00 | 41.277.600,00 (2026-07-15) | 46.782.000,00 | 46.696.500,00 |
| Personal | Nómina | 216.000.000,00 | 216.000.000,00 (2026-09-30) | 216.000.000,00 | 216.000.000,00 |
| Tecnología | Licencias | 49.680.000,00 | 48.686.400,00 (2026-09-30) | 49.586.400,00 | 48.529.800,00 |
| Tecnología | PRY-310 | 64.800.000,00 | 63.504.000,00 (2026-09-30) | 62.856.000,00 | 63.342.000,00 |

**Al ritmo:** el ejecutado más el mayor entre el promedio mensual por los meses que faltan y lo comprometido. **Al plan:** el ejecutado más lo que falta del aprobado según su distribución mensual.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

*(Son las mismas diez del informe de ejecución de arriba.)*

## Fuentes

- `presupuesto-2026/30-proyecciones/proyeccion-operaciones-2026-07-15.csv`

---

Quedaron registradas cuatro corridas (`budget-scan`, `variance-report`, `forecast` y `budget-wake`) con caso 2026-09. Lo que mostré está en `estado-finanzas/3101778341-generadora-eolica-de-guanacaste-sintetica/corridas/salida-budget-wake.md`, donde la proyección conserva su lista de preguntas completa.