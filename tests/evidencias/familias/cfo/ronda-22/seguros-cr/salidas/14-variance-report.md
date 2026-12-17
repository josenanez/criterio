# /criterio-budget:variance-report 

Términos vigentes (aceptados por José Francisco Ñáñez). Corte 2026-09, versión 2 del presupuesto. Una línea está sobre el umbral configurado y Administración se declara dentro del presupuesto sin que los números lo sostengan.

# Ejecución contra aprobado · Aseguradora del Pacífico Central (sintética) · presupuesto 2026, corte 2026-09

**Entidad:** Aseguradora del Pacífico Central (sintética) (3101516239) · **Fecha de corte:** 2026-09 · **Procesado:** 2026-10-06 · **Agente:** Tomás, versión 2.4.2 · **Aprueba:** Gerencia financiera · **Comando:** `variance-report`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | El área se reporta dentro del presupuesto y los números no lo sostienen (`declared_vs_evidence`) | Administración se reporta dentro del presupuesto (presupuesto-2026/30-proyecciones/correo-administracion.md) y 1 línea(s) no lo sostienen: Servicios públicos | 4.455.000,00 | — | — | `presupuesto-2026/30-proyecciones/correo-administracion.md` |
| 2 | Lo ejecutado al corte se aparta del presupuesto más del porcentaje configurado (`variance_over_threshold`) | Administración · Servicios públicos: ejecutado 34.155.000,00 contra 29.700.000,00 aprobado al corte (+15,0 %) | 4.455.000,00 | — | — | `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx` fila 2 · `2026-01/10-contabilidad/libro-mayor.csv` fila 2 · `2026-02/10-contabilidad/libro-mayor.csv` fila 2 |

## El resultado

Versión vigente: **2** (`presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx`) · periodos procesados: 2026-01 a 2026-09

| Área | Línea | Aprobado | Al corte | Ejecutado | Comprometido | Disponible | Desviación | % |
|---|---|---|---|---|---|---|---|---|
| Administración | Servicios públicos | 39.600.000,00 | 29.700.000,00 | 34.155.000,00 | 990.000,00 | 4.455.000,00 | 4.455.000,00 | 15,00 |
| Administración | Mantenimiento | 26.400.000,00 | 19.800.000,00 | 19.206.000,00 | 660.000,00 | 6.534.000,00 | -594.000,00 | -3,00 |
| Comercial | Eventos | 23.100.000,00 | 16.500.000,00 | 16.005.000,00 | 660.000,00 | 6.435.000,00 | -495.000,00 | -3,00 |
| Comercial | Publicidad | 49.500.000,00 | 37.950.000,00 | 36.811.500,00 | 1.155.000,00 | 11.533.500,00 | -1.138.500,00 | -3,00 |
| Operaciones | Transporte | 51.480.000,00 | 37.290.000,00 | 36.171.300,00 | 1.419.000,00 | 13.889.700,00 | -1.118.700,00 | -3,00 |
| Tecnología | Licencias | 60.720.000,00 | 46.860.000,00 | 45.454.200,00 | 1.386.000,00 | 13.879.800,00 | -1.405.800,00 | -3,00 |
| Tecnología | PRY-310 | 79.200.000,00 | 59.400.000,00 | 57.618.000,00 | 1.980.000,00 | 19.602.000,00 | -1.782.000,00 | -3,00 |
| Personal | Nómina | 264.000.000,00 | 198.000.000,00 | 198.000.000,00 | 6.600.000,00 | 59.400.000,00 | 0,00 | 0,00 |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Cuál es la versión aprobada? → La más reciente de 10-aprobado/ (v2, 2026-06-30); el acta 01 aprueba la v1 y el acta 05 el traslado que la origina
- ¿Quién es el responsable de cada área? → No encontrado en los documentos
- ¿Fechas del comité de presupuesto? → No encontradas; el acta 06 solo dice «el próximo comité»

## Fuentes

- `2026-01/10-contabilidad/libro-mayor.csv`
- `2026-02/10-contabilidad/libro-mayor.csv`
- `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx`
- `presupuesto-2026/30-proyecciones/correo-administracion.md`

La corrida quedó registrada como `2026-10-06-variance-report-1`. La salida completa está en `estado-finanzas/3101516239-aseguradora-del-pacifico-central-sintetica/corridas/salida-variance-report.md`.

Dos notas sobre lo anterior:
- En la lista de periodos del reporte, escribí «2026-01 a 2026-09» en lugar de los nueve meses uno por uno. El archivo guardado tiene la misma abreviación, así que difiere en eso de la salida literal del motor. El resultado del motor está en `<estado>/presupuesto/2026/reporte-variance-report.md`.
- Mi nota de la corrida dice «0 gasto sin línea». El reporte no menciona gasto sin línea, y no verifiqué ese dato por separado.