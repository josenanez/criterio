# /criterio-budget:variance-report 

Los términos están vigentes. Los aceptó José Francisco Ñáñez el 2026-10-06. Corrí el reporte de ejecución contra la versión 2 del presupuesto 2026, con corte a 2026-09.

Administración declara estar dentro del presupuesto, pero la línea Servicios públicos no lo sostiene. Esa diferencia entre lo declarado y lo calculado es el hallazgo.

# Ejecución contra aprobado · Consultores del Pacífico Guatemalteco (sintéticos) · presupuesto 2026, corte 2026-09

**Entidad:** Consultores del Pacífico Guatemalteco (sintéticos) (71452362) · **Fecha de corte:** 2026-09 · **Procesado:** 2026-10-06 · **Agente:** Tomás, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `variance-report`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | El área se reporta dentro del presupuesto y los números no lo sostienen (`declared_vs_evidence`) | Administración se reporta dentro del presupuesto (presupuesto-2026/30-proyecciones/correo-administracion.md) y 1 línea(s) no lo sostienen: Servicios públicos | 36,450.00 | — | — | `presupuesto-2026/30-proyecciones/correo-administracion.md` |
| 2 | Lo ejecutado al corte se aparta del presupuesto más del porcentaje configurado (`variance_over_threshold`) | Administración · Servicios públicos: ejecutado 279,450.00 contra 243,000.00 aprobado al corte (+15.0 %) | 36,450.00 | — | — | `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx` fila 2 · `2026-01/10-contabilidad/libro-mayor.xlsx` fila 2 · `2026-02/10-contabilidad/libro-mayor.xlsx` fila 2 |

## El resultado

Versión vigente: **2** (`presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx`) · periodos procesados: 2026-01, 2026-02, 2026-03, 2026-04, 2026-05, 2026-06, 2026-07, 2026-08, 2026-09

| Área | Línea | Aprobado | Al corte | Ejecutado | Comprometido | Disponible | Desviación | % |
|---|---|---|---|---|---|---|---|---|
| Administración | Servicios públicos | 324,000.00 | 243,000.00 | 279,450.00 | 8,100.00 | 36,450.00 | 36,450.00 | 15.00 |
| Administración | Mantenimiento | 216,000.00 | 162,000.00 | 157,140.00 | 5,400.00 | 53,460.00 | -4,860.00 | -3.00 |
| Comercial | Eventos | 189,000.00 | 135,000.00 | 130,950.00 | 5,400.00 | 52,650.00 | -4,050.00 | -3.00 |
| Comercial | Publicidad | 405,000.00 | 310,500.00 | 301,185.00 | 9,450.00 | 94,365.00 | -9,315.00 | -3.00 |
| Operaciones | Transporte | 378,000.00 | 283,500.00 | 274,995.00 | 9,450.00 | 93,555.00 | -8,505.00 | -3.00 |
| Tecnología | Licencias | 540,000.00 | 405,000.00 | 392,850.00 | 13,500.00 | 133,650.00 | -12,150.00 | -3.00 |
| Tecnología | PRY-310 | 648,000.00 | 486,000.00 | 471,420.00 | 16,200.00 | 160,380.00 | -14,580.00 | -3.00 |
| Personal | Nómina | 2,160,000.00 | 1,620,000.00 | 1,620,000.00 | 54,000.00 | 486,000.00 | 0.00 | 0.00 |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Entidad y año presupuestal? → Consultores del Pacífico Guatemalteco (sintéticos), NIT 71452362, presupuesto 2026, corte 2026-09 (tomado de la configuración de Clara y de presupuesto-2026/)
- ¿Cuál es la versión aprobada? → La vigente es la más reciente de 10-aprobado/ (v2, 2026-06-30); la v1 la aprueba el acta 01 del 2026-01-20 y el acta 05 aprueba el traslado. No se fija approved_version.
- ¿Áreas y responsables? → Áreas del mapeo: Administración, Comercial, Tecnología, Operaciones, Personal. Ningún documento nombra responsables: no encontrado.
- ¿Mapeo de cuentas a líneas? → 00-referencia/mapeo-presupuesto.csv
- ¿Umbrales? → Los de config.example.json: desviación 10 %, comprometido 95 %, proyección vencida a los 45 días. Son configuración, no norma.
- ¿Fechas del comité? → Ningún documento fija la fecha del próximo comité: queda vacío.
- ¿Fichas PMO? → estado-pmo/records (PRY-310.json encontrado)
- ¿Dónde se guarda el estado? → estado-finanzas/71452362-consultores-del-pacifico-guatemalteco-sinteticos (el mismo de Clara)
- ¿Términos? → Aceptados por José Francisco Ñáñez, 2026-10-06
- ¿Marcar la carpeta con _CRITERIO_FINANZAS.txt? → Sí (respuesta sugerida)

## Fuentes

- `2026-01/10-contabilidad/libro-mayor.xlsx`
- `2026-02/10-contabilidad/libro-mayor.xlsx`
- `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx`
- `presupuesto-2026/30-proyecciones/correo-administracion.md`

La corrida quedó registrada como `2026-10-06-variance-report-1`.