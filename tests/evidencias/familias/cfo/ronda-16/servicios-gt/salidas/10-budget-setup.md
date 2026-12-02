# /criterio-budget:budget-setup finanzas/71452362-consultores-del-pacifico-guatemalteco-sinteticos

Soy Tomás. Pongo el presupuesto al lado de su gemelo, la ejecución, y te digo dónde se separan.

Encontré una sola carpeta candidata, `finanzas/71452362-consultores-del-pacifico-guatemalteco-sinteticos`. Tiene `00-referencia/`, 9 periodos y `presupuesto-2026`, así que trabajé sobre ella. Como en esta prueba nadie responde, tomé de los documentos la respuesta a cada pregunta:

- **Entidad y año:** Consultores del Pacífico Guatemalteco (sintéticos), NIT 71452362. Presupuesto 2026 con corte a 2026-09.
- **Versión:** rige la más reciente de `10-aprobado/`, la v2 del 2026-06-30. El acta 01 (2026-01-20) aprueba la v1 y el acta 05 (2026-06-28) aprueba el traslado de Publicidad a Eventos.
- **Áreas:** Administración, Comercial, Tecnología, Operaciones y Personal. Ningún documento dice quién es responsable de cada una.
- **Mapeo de cuentas a líneas:** `00-referencia/mapeo-presupuesto.csv`.
- **Umbrales:** desviación del 10 %, comprometido del 95 % y proyección vencida a los 45 días. Son configuración, no norma.
- **Comité:** ninguna acta fija la fecha del próximo, así que quedó vacía. El acta 06 deja un compromiso abierto: Administración revisa el contrato de vigilancia.
- **Fichas PMO:** están en `estado-pmo/records` (PRY-310).
- **Estado:** `estado-finanzas/71452362-consultores-del-pacifico-guatemalteco-sinteticos`, la misma carpeta que usa Clara.
- **Términos:** se mostraron tal cual y los acepta José Francisco Ñáñez.
- **Marca:** dejé `_CRITERIO_FINANZAS.txt` en la carpeta.

## Listo — Consultores del Pacífico Guatemalteco (sintéticos) · presupuesto 2026

**Lo que miré:** 2 versiones · contabilidad de 2026-01 a 2026-09 · 3 actas
**Versión aprobada:** la 2 (`presupuesto-2026-v2-2026-06-30.xlsx`). La v1 tiene el acta 01 del 2026-01-20 y el traslado tiene el acta 05 del 2026-06-28.
**Términos:** aceptados para la versión 1.8.0 · comprobante en `.criterio/terminos/aceptacion-criterio-budget-1.8.0-2026-10-06.md` y `.pdf`

Administración dice que va dentro del presupuesto, pero su línea de Servicios públicos no lo sostiene. El cálculo también encontró una proyección vencida, que este reporte no incluye: la muestra `/criterio-budget:forecast`.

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

**Cuándo vuelvo:** cuando llegue la contabilidad de un mes nuevo, antes de cada comité y una vez por semana por los compromisos. No hay tarea programada, porque en esta prueba nadie la autorizó. Se corre a mano con `/criterio-budget:budget-wake`.

La configuración quedó en `.criterio/presupuesto/71452362/config.json` y la corrida quedó registrada como `2026-10-06-budget-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.