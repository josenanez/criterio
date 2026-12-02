# /criterio-budget:budget-setup finanzas/20770000018-gas-natural-del-cusco-sintetica

## Listo — Gas Natural del Cusco (sintética) · RUC 20770000018 · presupuesto 2026

**Lo que miré:** 2 versiones del presupuesto · contabilidad de 2026-01 a 2026-09 · 3 actas

**Versión aprobada:** rige la v2 (`10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx`). La v1 la aprueba el acta 01 (`40-actas/acta-01-aprobacion.md`, 2026-01-20), y el acta 05 (`40-actas/acta-05-traslado.docx`, 2026-06-28) aprueba el traslado de Publicidad a Eventos.

**Términos:** aceptados por José Francisco Ñáñez para la versión 1.8.0 (términos 1.6). El comprobante quedó en `.criterio/terminos/aceptacion-criterio-budget-1.8.0-2026-10-06.md` y en `.pdf`.

Además de lo que trae el reporte, al calcular aparecieron 2 cambios entre las versiones sin un acta que los apruebe (`transfer_without_approval`). El detalle sale con `/criterio-budget:transfer-log`. También sigue abierto el compromiso del acta 06: Administración debe revisar el contrato de vigilancia antes del próximo comité.

# Ejecución contra aprobado · Gas Natural del Cusco (sintética) · presupuesto 2026, corte 2026-09

**Entidad:** Gas Natural del Cusco (sintética) (20770000018) · **Fecha de corte:** 2026-09 · **Procesado:** 2026-10-06 · **Agente:** Tomás, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `variance-report`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | El área se reporta dentro del presupuesto y los números no lo sostienen (`declared_vs_evidence`) | Administración se reporta dentro del presupuesto (presupuesto-2026/30-proyecciones/correo-administracion.md) y 1 línea(s) no lo sostienen: Servicios públicos | 20,250.00 | — | — | `presupuesto-2026/30-proyecciones/correo-administracion.md` |
| 2 | Lo ejecutado al corte se aparta del presupuesto más del porcentaje configurado (`variance_over_threshold`) | Administración · Servicios públicos: ejecutado 155,250.00 contra 135,000.00 aprobado al corte (+15.0 %) | 20,250.00 | — | — | `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx` fila 2 · `2026-01/10-contabilidad/libro-mayor.xlsx` fila 2 · `2026-02/10-contabilidad/libro-mayor.xlsx` fila 2 |

## El resultado

Versión vigente: **2** (`presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx`) · periodos procesados: 2026-01, 2026-02, 2026-03, 2026-04, 2026-05, 2026-06, 2026-07, 2026-08, 2026-09

| Área | Línea | Aprobado | Al corte | Ejecutado | Comprometido | Disponible | Desviación | % |
|---|---|---|---|---|---|---|---|---|
| Administración | Servicios públicos | 180,000.00 | 135,000.00 | 155,250.00 | 4,500.00 | 20,250.00 | 20,250.00 | 15.00 |
| Administración | Mantenimiento | 120,000.00 | 90,000.00 | 87,300.00 | 3,000.00 | 29,700.00 | -2,700.00 | -3.00 |
| Comercial | Eventos | 105,000.00 | 75,000.00 | 72,750.00 | 3,000.00 | 29,250.00 | -2,250.00 | -3.00 |
| Comercial | Publicidad | 225,000.00 | 172,500.00 | 167,325.00 | 5,250.00 | 52,425.00 | -5,175.00 | -3.00 |
| Operaciones | Transporte | 234,000.00 | 169,500.00 | 164,415.00 | 6,450.00 | 63,135.00 | -5,085.00 | -3.00 |
| Tecnología | Licencias | 276,000.00 | 213,000.00 | 206,610.00 | 6,300.00 | 63,090.00 | -6,390.00 | -3.00 |
| Tecnología | PRY-310 | 360,000.00 | 270,000.00 | 261,900.00 | 9,000.00 | 89,100.00 | -8,100.00 | -3.00 |
| Personal | Nómina | 1,200,000.00 | 900,000.00 | 900,000.00 | 30,000.00 | 270,000.00 | 0.00 | 0.00 |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Es esta la carpeta de la entidad? → Sí: la única candidata, marcada como Gas Natural del Cusco (sintética) · RUC 20770000018 (respuesta sugerida, sesión de prueba)
- ¿La entidad y el año presupuestal? → Gas Natural del Cusco (sintética), RUC 20770000018, año 2026, corte 2026-09 (tomado de la configuración de Clara y de los periodos de la carpeta)
- ¿Cuál es la versión aprobada? → La vigente es la más reciente de 10-aprobado/ (v2, 2026-06-30); la v1 la aprueba el acta 01 del 2026-01-20 y el acta 05 del 2026-06-28 aprueba el traslado (respuesta sugerida)
- ¿Las áreas y su responsable? → Áreas del mapeo: Administración, Comercial, Tecnología, Operaciones, Personal; ningún documento nombra responsables: no encontrado
- ¿El mapeo de cuentas a líneas? → 00-referencia/mapeo-presupuesto.csv
- ¿Los umbrales? → Los de config.example.json: desviación 10 %, comprometido 95 %, proyección vencida a los 45 días (configuración, no norma)
- ¿Las fechas del comité de presupuesto? → No hay fechas de comités futuros en los documentos; el último fue el 2026-09-10 (acta 06). Sin fechas
- ¿Dónde están las fichas de la familia PMO? → estado-pmo/records (encontré PRY-310.json)
- ¿Dónde guardo el estado? → estado-finanzas/20770000018, el mismo que fijó el setup de Clara
- ¿Acepta los términos? → Sí, José Francisco Ñáñez, 2026-10-06
- ¿Marco la carpeta? → Ya está marcada con _CRITERIO_FINANZAS.txt desde el 2026-10-06; no se vuelve a marcar

## Fuentes

- `2026-01/10-contabilidad/libro-mayor.xlsx`
- `2026-02/10-contabilidad/libro-mayor.xlsx`
- `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx`
- `presupuesto-2026/30-proyecciones/correo-administracion.md`

**Cuándo vuelvo:** cuando llegue la contabilidad de un mes nuevo, antes de cada comité y una vez por semana para revisar los compromisos. Quedó **sin reloj**: no creé la tarea programada porque en esta sesión de prueba nadie le dio un sí explícito. Para correrlo a mano: `/criterio-budget:budget-wake`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.

---

La configuración quedó en `.criterio/presupuesto/20770000018/config.json`, la ficha del presupuesto en `estado-finanzas/20770000018/presupuesto/2026/ficha.json` y la corrida registrada como `2026-10-06-budget-setup-1`.