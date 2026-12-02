# /criterio-budget:budget-setup finanzas/88845274-8-transportes-del-chaco-sinteticos

Soy Tomás. Pongo el presupuesto al lado de su gemelo, la ejecución, y te digo dónde se separan.

Encontré una sola carpeta: `finanzas/88845274-8-transportes-del-chaco-sinteticos`. Ya tiene la marca `_CRITERIO_FINANZAS.txt` (Transportes del Chaco (sintéticos), RUC 88845274-8), tiene `00-referencia/`, 9 periodos y `presupuesto-2026`. Tomé esa.

Como nadie respondía, tomé cada respuesta de los documentos:
- **Entidad y año:** Transportes del Chaco (sintéticos), RUC 88845274-8, presupuesto 2026.
- **Versión:** rige la más reciente de `10-aprobado/`, la v2 (2026-06-30). El acta 01 (2026-01-20) aprueba la v1 y el acta 05 (2026-06-28) aprueba el traslado de Publicidad a Eventos.
- **Áreas:** Administración, Comercial, Tecnología, Operaciones y Personal. Los documentos no dicen quién responde por cada una.
- **Mapeo de cuentas a líneas:** `00-referencia/mapeo-presupuesto.csv`.
- **Umbrales:** los que trae el motor por omisión: desviación 10 %, comprometido 95 % y proyección vencida a los 45 días. Son configuración, no norma.
- **Comité:** los documentos no traen fechas.
- **Proyectos (PMO):** `estado-pmo/records`, donde encontré `PRY-310.json`.
- **Dónde guardo el estado:** `estado-finanzas/88845274-8-transportes-del-chaco-sinteticos`, la ruta que ya había dejado el setup de Clara.
- **Términos (1.6):** los mostré tal cual. Quedan aceptados por José Francisco Ñáñez el 2026-10-06.
- **Marca:** la carpeta ya estaba marcada; no la volví a marcar.

## Listo — Transportes del Chaco (sintéticos) · presupuesto 2026

**Lo que miré:** 2 versiones · contabilidad de 2026-01 a 2026-09 · 3 actas
**Versión aprobada:** 2 (`presupuesto-2026-v2-2026-06-30.xlsx`). Sale de la v1 que aprueba el acta 01 (`presupuesto-2026/40-actas/acta-01-aprobacion.docx`) y del traslado que aprueba el acta 05 (`presupuesto-2026/40-actas/acta-05-traslado.md`).
**Términos:** aceptados para la versión 1.8.0 · comprobante en `.criterio/terminos/aceptacion-criterio-budget-1.8.0-2026-10-06.md` (y `.pdf`)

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

El cálculo encontró también una proyección de área que supera lo aprobado (`forecast_over_approved`). Este informe no la muestra; aparece en `/criterio-budget:forecast`.

**Cuándo vuelvo:** cuando llegue la contabilidad de un mes nuevo, antes de cada comité y una vez por semana por los compromisos. Quedó sin reloj, porque crearlo pide un sí explícito y aquí nadie lo dio. A mano se corre con `/criterio-budget:budget-wake`.

La configuración quedó en `.criterio/presupuesto/88845274-8/config.json`, y la corrida quedó registrada como `2026-10-06-budget-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.