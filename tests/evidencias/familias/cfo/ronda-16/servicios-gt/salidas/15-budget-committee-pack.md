# /criterio-budget:budget-committee-pack 

Paquete para el comité: tres puntos de decisión y un compromiso del comité anterior que sigue abierto. Ningún documento prueba que se haya cumplido. El paquete no recomienda la decisión; la toma el comité.

# Paquete del comité de presupuesto · Consultores del Pacífico Guatemalteco (sintéticos) · presupuesto 2026, corte 2026-09

**Entidad:** Consultores del Pacífico Guatemalteco (sintéticos) (71452362) · **Fecha de corte:** 2026-09 · **Procesado:** 2026-10-06 · **Agente:** Tomás, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `budget-committee-pack`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | El área se reporta dentro del presupuesto y los números no lo sostienen (`declared_vs_evidence`) | Administración se reporta dentro del presupuesto (presupuesto-2026/30-proyecciones/correo-administracion.md) y 1 línea(s) no lo sostienen: Servicios públicos | 36,450.00 | — | — | `presupuesto-2026/30-proyecciones/correo-administracion.md` |
| 2 | Lo ejecutado al corte se aparta del presupuesto más del porcentaje configurado (`variance_over_threshold`) | Administración · Servicios públicos: ejecutado 279,450.00 contra 243,000.00 aprobado al corte (+15.0 %) | 36,450.00 | — | — | `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx` fila 2 · `2026-01/10-contabilidad/libro-mayor.xlsx` fila 2 · `2026-02/10-contabilidad/libro-mayor.xlsx` fila 2 |
| 3 | La proyección del área no se actualizó en los días configurados (`forecast_stale`) | Operaciones · Transporte: la proyección del área es del 2026-07-15, hace 83 días | — | — | 83 | `presupuesto-2026/30-proyecciones/proyeccion-operaciones-2026-07-15.csv` fila 2 |

## El resultado

Los puntos de decisión son las señales de arriba. Cada una lleva su cifra y su cita; quién decide lo dice el acta del comité.

| Compromiso del comité anterior | Responsable | Estado | Evidencia |
|---|---|---|---|
| Administración revisa el contrato de vigilancia antes del próximo comité | Administración | abierto | — |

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
- `presupuesto-2026/30-proyecciones/proyeccion-operaciones-2026-07-15.csv`

La corrida quedó registrada como `2026-10-06-budget-committee-pack-1`, con 3 hallazgos.