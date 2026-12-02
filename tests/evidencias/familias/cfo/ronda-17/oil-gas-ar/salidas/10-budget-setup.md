# /criterio-budget:budget-setup finanzas/30717331598-operadora-de-vaca-muerta-sintetica

Soy Tomás. Pongo el presupuesto al lado de su gemelo, la ejecución, y te digo dónde se separan.

Encontré una sola carpeta candidata: 1. `finanzas/30717331598-operadora-de-vaca-muerta-sintetica`. Ya tiene la marca `_CRITERIO_FINANZAS.txt` (Operadora de Vaca Muerta Sintética · CUIT 30717331598), además de `00-referencia/`, 9 periodos y `presupuesto-2026`. Uso esa.

Nadie podía contestar en esta sesión, así que tomé cada respuesta de los documentos:
- **Entidad y año:** Operadora de Vaca Muerta Sintética, CUIT 30717331598, presupuesto 2026. Ya los había fijado el setup de Clara.
- **Versión:** rige la v2 (2026-06-30), que es la más reciente de `10-aprobado/`. El acta 01 aprueba la v1 y el acta 05 aprueba el traslado de Publicidad a Eventos.
- **Áreas:** Administración, Comercial, Tecnología, Operaciones y Personal, sacadas del mapeo. Los documentos no dicen quién responde por cada una.
- **Mapeo de cuentas:** `00-referencia/mapeo-presupuesto.csv`.
- **Umbrales:** desviación 10 %, comprometido 95 % y proyección vencida a los 45 días. Son valores de configuración, no una norma.
- **Comité:** los documentos no traen una fecha próxima. El último fue el 2026-09-10 (acta 06).
- **Proyectos (PMO):** encontré `estado-pmo/records/PRY-310.json`, así que uso `estado-pmo/records`.
- **Dónde guardo lo que encuentro:** `estado-finanzas/30717331598-operadora-de-vaca-muerta-sintetica`, la misma carpeta que usa Clara.
- **Términos:** *Criterio entrega a la dirección análisis contrastado contra la evidencia: cada cifra, cada señal y cada vencimiento con la cita del documento del que sale. No sustituye el juicio de quien decide ni la asesoría profesional: la decisión, y su verificación, son de quien la firma. Procesa los documentos que usted le indique y dice lo que muestran; lo que se acordó fuera de ellos no lo conoce. Lo ejecuta un modelo de lenguaje (LLM), que puede equivocarse, y por eso ningún dato llega sin su fuente. Sus documentos se procesan en la infraestructura de la plataforma de IA donde lo ejecuta, no solo en su equipo. Cada versión se prueba antes de publicarse y su evidencia es pública; la garantía y la responsabilidad son las de la licencia Apache 2.0. Se acepta una vez y deja un comprobante en Markdown y PDF con su huella SHA-256; actualizar no pide aceptar de nuevo, salvo que estos términos cambien. Términos completos y nota legal: https://www.josenanez.com/es/agents/criterio-pmo/legal*. Los aceptó José Francisco Ñáñez el 2026-10-06.
- **Marca de la carpeta:** ya estaba puesta, así que no la vuelvo a poner.
- **Revisión diaria automática:** no la creé porque nadie dijo que sí. Se corre a mano con `/criterio-budget:budget-wake`.

El cálculo también encontró 2 señales `budget_version_mismatch` que este reporte no muestra. Se ven con `/criterio-budget:transfer-log`.

## Listo — Operadora de Vaca Muerta Sintética · presupuesto 2026

**Lo que miré:** 2 versiones · contabilidad de 2026-01 a 2026-09 · 3 actas
**Versión aprobada:** 2 (`presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx`). Sale de la v1, aprobada en el acta 01 (`acta-01-aprobacion.docx`, 2026-01-20), y del traslado del acta 05 (`acta-05-traslado.docx`, 2026-06-28).
**Términos:** aceptados para la versión 1.8.0 (términos 1.6). El comprobante está en `.criterio/terminos/aceptacion-criterio-budget-1.8.0-2026-10-06.md` y `.pdf`.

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

**Cuándo vuelvo:** cuando llegue la contabilidad de un mes nuevo, antes de cada comité y una vez por semana para revisar los compromisos. No quedó ninguna revisión automática programada.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.

---
La configuración quedó en `.criterio/presupuesto/30717331598/config.json`. La ficha, en `estado-finanzas/30717331598-operadora-de-vaca-muerta-sintetica/presupuesto/2026/ficha.json`. La corrida quedó registrada como `2026-10-06-budget-setup-1`.