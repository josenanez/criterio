# /criterio-budget:budget-wake 

Hoy (2026-10-06) tocaban el barrido, la ejecución y la proyección: el motor encontró contabilidad nueva de 2026-01 a 2026-08. El barrido no encontró nada nuevo, cambiado ni borrado (64 archivos), así que la ficha quedó igual. Nadie había dejado peticiones abiertas.

# Ejecución contra aprobado · Constructora del Paraná (sintética) · presupuesto 2026, corte 2026-09

**Entidad:** Constructora del Paraná (sintética) (30715660438) · **Fecha de corte:** 2026-09 · **Procesado:** 2026-10-06 · **Agente:** Tomás, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `variance-report`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Ejecutado más comprometido se acerca a lo aprobado sin holgura (`committed_near_approved`) | Administración · Mantenimiento: ejecutado más comprometido es 96,0 % de lo aprobado en el año | -2.375.000,00 | — | — | `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx` fila 3 · `2026-01/10-contabilidad/libro-mayor.csv` fila 4 · `2026-02/10-contabilidad/libro-mayor.csv` fila 4 |

## El resultado

Versión vigente: **2** (`presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx`) · periodos procesados: 2026-01, 2026-02, 2026-03, 2026-04, 2026-05, 2026-06, 2026-07, 2026-08, 2026-09

| Área | Línea | Aprobado | Al corte | Ejecutado | Comprometido | Disponible | Desviación | % |
|---|---|---|---|---|---|---|---|---|
| Administración | Mantenimiento | 60.000.000,00 | 45.000.000,00 | 43.650.000,00 | 13.975.000,00 | 2.375.000,00 | -1.350.000,00 | -3,00 |
| Administración | Servicios públicos | 90.000.000,00 | 67.500.000,00 | 65.475.000,00 | 2.250.000,00 | 22.275.000,00 | -2.025.000,00 | -3,00 |
| Comercial | Eventos | 52.500.000,00 | 37.500.000,00 | 36.375.000,00 | 1.500.000,00 | 14.625.000,00 | -1.125.000,00 | -3,00 |
| Comercial | Publicidad | 112.500.000,00 | 86.250.000,00 | 83.662.500,00 | 2.625.000,00 | 26.212.500,00 | -2.587.500,00 | -3,00 |
| Operaciones | Transporte | 117.000.000,00 | 84.750.000,00 | 82.207.500,00 | 3.225.000,00 | 31.567.500,00 | -2.542.500,00 | -3,00 |
| Tecnología | Licencias | 138.000.000,00 | 106.500.000,00 | 103.305.000,00 | 3.150.000,00 | 31.545.000,00 | -3.195.000,00 | -3,00 |
| Tecnología | PRY-310 | 180.000.000,00 | 135.000.000,00 | 130.950.000,00 | 4.500.000,00 | 44.550.000,00 | -4.050.000,00 | -3,00 |
| Personal | Nómina | 600.000.000,00 | 450.000.000,00 | 450.000.000,00 | 15.000.000,00 | 135.000.000,00 | 0,00 | 0,00 |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Cuál es la entidad y el año presupuestal? → Constructora del Paraná (sintética), CUIT 30715660438, presupuesto 2026, corte 2026-09 (sugerida desde la configuración de Clara y el inventario)
- ¿Cuál es la versión aprobada? → La más reciente de 10-aprobado/ (v2, 2026-06-30); el acta 01 del 2026-01-20 aprueba la versión 1 y el acta 05 aprueba un traslado (sugerida desde los documentos)
- ¿Las áreas y su responsable? → Áreas del mapeo: Administración, Comercial, Tecnología, Operaciones, Personal; responsables: no sé (no están en los documentos)
- ¿El mapeo de cuentas a líneas? → 00-referencia/mapeo-presupuesto.csv
- ¿Los umbrales? → Los de config.example.json: desviación 10 %, comprometido 95 %, proyección vencida 45 días
- ¿Las fechas del comité de presupuesto? → No sé: ningún documento las trae
- ¿Dónde están las fichas de proyectos PMO? → estado-pmo/records (PRY-310.json)
- ¿Dónde guardo el estado? → estado-finanzas/30715660438-constructora-del-parana-sintetica
- ¿Dejo la marca _CRITERIO_FINANZAS.txt? → No (sesión sin interfaz; nadie la autorizó)

## Fuentes

- `2026-01/10-contabilidad/libro-mayor.csv`
- `2026-02/10-contabilidad/libro-mayor.csv`
- `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx`

---

# Proyección al cierre del año · Constructora del Paraná (sintética) · presupuesto 2026, corte 2026-09

**Entidad:** Constructora del Paraná (sintética) (30715660438) · **Fecha de corte:** 2026-09 · **Procesado:** 2026-10-06 · **Agente:** Tomás, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `forecast`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | El informe usa una versión del presupuesto distinta de la aprobada (`budget_version_mismatch`) | presupuesto-2026/30-proyecciones/proyeccion-comercial-2026-09-30.csv: Comercial · Eventos usa la versión 1 y la aprobada es la 2 | — | — | — | `presupuesto-2026/30-proyecciones/proyeccion-comercial-2026-09-30.csv` fila 3 |
| 2 | El informe usa una versión del presupuesto distinta de la aprobada (`budget_version_mismatch`) | presupuesto-2026/30-proyecciones/proyeccion-comercial-2026-09-30.csv: Comercial · Publicidad usa la versión 1 y la aprobada es la 2 | — | — | — | `presupuesto-2026/30-proyecciones/proyeccion-comercial-2026-09-30.csv` fila 2 |

## El resultado

| Área | Línea | Aprobado | Proyección del área | Al ritmo | Al plan |
|---|---|---|---|---|---|
| Administración | Mantenimiento | 60.000.000,00 | 58.800.000,00 (2026-09-30) | 58.200.000,00 | 58.650.000,00 |
| Administración | Servicios públicos | 90.000.000,00 | 88.200.000,00 (2026-09-30) | 87.300.000,00 | 87.975.000,00 |
| Comercial | Eventos | 52.500.000,00 | 51.450.000,00 (2026-09-30) | 48.500.000,00 | 51.375.000,00 |
| Comercial | Publicidad | 112.500.000,00 | 110.250.000,00 (2026-09-30) | 111.550.000,00 | 109.912.500,00 |
| Operaciones | Transporte | 117.000.000,00 | 114.660.000,00 (2026-09-30) | 109.610.000,00 | 114.457.500,00 |
| Personal | Nómina | 600.000.000,00 | 600.000.000,00 (2026-09-30) | 600.000.000,00 | 600.000.000,00 |
| Tecnología | Licencias | 138.000.000,00 | 135.240.000,00 (2026-09-30) | 137.740.000,00 | 134.805.000,00 |
| Tecnología | PRY-310 | 180.000.000,00 | 176.400.000,00 (2026-09-30) | 174.600.000,00 | 175.950.000,00 |

**Al ritmo:** el ejecutado más el mayor entre el promedio mensual por los meses que faltan y lo comprometido. **Al plan:** el ejecutado más lo que falta del aprobado según su distribución mensual.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Cuál es la entidad y el año presupuestal? → Constructora del Paraná (sintética), CUIT 30715660438, presupuesto 2026, corte 2026-09 (sugerida desde la configuración de Clara y el inventario)
- ¿Cuál es la versión aprobada? → La más reciente de 10-aprobado/ (v2, 2026-06-30); el acta 01 del 2026-01-20 aprueba la versión 1 y el acta 05 aprueba un traslado (sugerida desde los documentos)
- ¿Las áreas y su responsable? → Áreas del mapeo: Administración, Comercial, Tecnología, Operaciones, Personal; responsables: no sé (no están en los documentos)
- ¿El mapeo de cuentas a líneas? → 00-referencia/mapeo-presupuesto.csv
- ¿Los umbrales? → Los de config.example.json: desviación 10 %, comprometido 95 %, proyección vencida 45 días
- ¿Las fechas del comité de presupuesto? → No sé: ningún documento las trae
- ¿Dónde están las fichas de proyectos PMO? → estado-pmo/records (PRY-310.json)
- ¿Dónde guardo el estado? → estado-finanzas/30715660438-constructora-del-parana-sintetica
- ¿Dejo la marca _CRITERIO_FINANZAS.txt? → No (sesión sin interfaz; nadie la autorizó)

## Fuentes

- `presupuesto-2026/30-proyecciones/proyeccion-comercial-2026-09-30.csv`

---

Corridas registradas con caso 2026-09: `budget-scan-2`, `variance-report-2`, `forecast-2` y `budget-wake-1`. Lo que se mostró quedó guardado en `<espacio>/estado-finanzas/30715660438-constructora-del-parana-sintetica/corridas/salida-budget-wake.md`.