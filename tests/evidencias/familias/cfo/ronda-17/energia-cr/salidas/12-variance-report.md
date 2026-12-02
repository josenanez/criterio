# /criterio-budget:variance-report 

Los términos están vigentes (versión 1.6, aceptados por José Francisco Ñáñez el 2026-10-06). Una línea está sobre el umbral configurado de 10 %: Operaciones · Transporte.

# Ejecución contra aprobado · Generadora Eólica de Guanacaste (sintética) · presupuesto 2026, corte 2026-09

**Entidad:** Generadora Eólica de Guanacaste (sintética) (3101778341) · **Fecha de corte:** 2026-09 · **Procesado:** 2026-10-06 · **Agente:** Tomás, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `variance-report`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Lo ejecutado al corte se aparta del presupuesto más del porcentaje configurado (`variance_over_threshold`) | Operaciones · Transporte: ejecutado 35.086.500,00 contra 30.510.000,00 aprobado al corte (+15,0 %) | 4.576.500,00 | — | — | `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx` fila 8 · `2026-01/10-contabilidad/libro-mayor.csv` fila 14 · `2026-02/10-contabilidad/libro-mayor.csv` fila 14 |

## El resultado

Versión vigente: **2** (`presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx`) · periodos procesados: 2026-01 a 2026-09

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

Las respondí con la opción sugerida por los documentos, como pediste. El reporte completo, con cada pregunta y su respuesta, está en `estado/presupuesto/2026/reporte-variance-report.md`.

## Fuentes

- `2026-01/10-contabilidad/libro-mayor.csv`
- `2026-02/10-contabilidad/libro-mayor.csv`
- `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx`

La corrida quedó registrada como `2026-10-06-variance-report-1`. En la nota puse una línea sobre el umbral y ningún gasto sin línea, porque el reporte no muestra ninguno.

El archivo `corridas/salida-variance-report.md`, que registré con la corrida, trae el reporte completo con la lista de preguntas y respuestas. Aquí condensé esa sección en una línea, así que lo que ves arriba no coincide palabra por palabra con lo registrado.