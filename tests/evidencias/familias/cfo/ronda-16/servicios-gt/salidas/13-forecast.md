# /criterio-budget:forecast 

Proyección al cierre de 2026 con corte 2026-09: la del área y dos calculadas, al ritmo y al plan, cada una con su supuesto. Ninguna es la correcta por definición; la decide una persona.

# Proyección al cierre del año · Consultores del Pacífico Guatemalteco (sintéticos) · presupuesto 2026, corte 2026-09

**Entidad:** Consultores del Pacífico Guatemalteco (sintéticos) (71452362) · **Fecha de corte:** 2026-09 · **Procesado:** 2026-10-06 · **Agente:** Tomás, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `forecast`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | La proyección del área no se actualizó en los días configurados (`forecast_stale`) | Operaciones · Transporte: la proyección del área es del 2026-07-15, hace 83 días | — | — | 83 | `presupuesto-2026/30-proyecciones/proyeccion-operaciones-2026-07-15.csv` fila 2 |

## El resultado

| Área | Línea | Aprobado | Proyección del área | Al ritmo | Al plan |
|---|---|---|---|---|---|
| Administración | Mantenimiento | 216,000.00 | 211,680.00 (2026-09-30) | 209,520.00 | 211,140.00 |
| Administración | Servicios públicos | 324,000.00 | 317,520.00 (2026-09-30) | 372,600.00 | 360,450.00 |
| Comercial | Eventos | 189,000.00 | 185,220.00 (2026-09-30) | 174,600.00 | 184,950.00 |
| Comercial | Publicidad | 405,000.00 | 396,900.00 (2026-09-30) | 401,580.00 | 395,685.00 |
| Operaciones | Transporte | 378,000.00 | 370,440.00 (2026-07-15) | 366,660.00 | 369,495.00 |
| Personal | Nómina | 2,160,000.00 | 2,160,000.00 (2026-09-30) | 2,160,000.00 | 2,160,000.00 |
| Tecnología | Licencias | 540,000.00 | 529,200.00 (2026-09-30) | 523,800.00 | 527,850.00 |
| Tecnología | PRY-310 | 648,000.00 | 635,040.00 (2026-09-30) | 628,560.00 | 633,420.00 |

**Al ritmo:** el ejecutado más el mayor entre el promedio mensual por los meses que faltan y lo comprometido. **Al plan:** el ejecutado más lo que falta del aprobado según su distribución mensual.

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

- `presupuesto-2026/30-proyecciones/proyeccion-operaciones-2026-07-15.csv`

---
Corrida registrada como `2026-10-06-forecast-1` (3 hallazgos).