# /criterio-budget:budget-setup finanzas/30715660438-constructora-del-parana-sintetica

Además de lo que trae este reporte, el cálculo encontró traslados entre versiones del presupuesto que ninguna acta cubre, y documentos que no usan la misma versión del presupuesto. Este reporte no los muestra: los detalla `/criterio-budget:transfer-log`.
Ninguna área tiene responsable en los documentos, por eso la columna «Responsable» va vacía.

## Listo — Constructora del Paraná (sintética) · presupuesto 2026

**Lo que miré:** 2 versiones · contabilidad de 2026-01 a 2026-09 · 3 actas
**Versión aprobada:** rige la 2 (`presupuesto-2026-v2-2026-06-30.xlsx`), que es la más reciente de `10-aprobado/`. El acta 01 (2026-01-20) aprueba la versión 1 y el acta 05 (2026-06-28) aprueba el traslado de Comercial · Publicidad a Comercial · Eventos.
**Términos:** aceptados para la versión 1.8.0 (términos 1.6) por José Francisco Ñáñez, el 2026-10-06 · comprobante en `.criterio/terminos/aceptacion-criterio-budget-1.8.0-2026-10-06.md` y `.pdf`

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

**Cuándo vuelvo:** cuando llegue la contabilidad de un mes nuevo, antes de cada comité (todavía no hay fechas) y una vez por semana por los compromisos. No dejé tarea programada porque nadie dio un sí explícito. Para correrlo a mano: `/criterio-budget:budget-wake`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.

---

La configuración quedó en `.criterio/presupuesto/30715660438/config.json`. Registré las tres actas en la ficha (`estado-finanzas/30715660438-constructora-del-parana-sintetica/presupuesto/2026/ficha.json`), y la corrida quedó como `2026-10-06-budget-setup-1`.