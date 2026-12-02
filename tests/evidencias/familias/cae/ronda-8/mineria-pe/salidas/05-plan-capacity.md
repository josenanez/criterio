# /criterio-audit-plan:plan-capacity 

Los términos están vigentes (versión 1.6), así que el reporte salió. Trae dos señales, y las cifras y fechas vienen del motor.

# Las horas del plan · Minera de los Andes Centrales Sintética · periodo 2026-11

**Fecha de corte:** 2026-11-24 · **Agente:** Prudencia 1.5.0 · **Comando:** `plan-capacity`

## Lo que hay que atender

| # | Señal | Qué | Cita |
|---|---|---|---|
| 1 | Un trabajo de aseguramiento sobre ciberseguridad o terceros no lleva el requisito temático vigente (`topical_requirement_missing`) | TR-02 · Ciberseguridad de la mina: empieza el 2026-03-02. El requisito temático de Ciberseguridad rige desde el 2026-02-05 y su programa no lo lleva. | `10-plan/plan_anual_2026.xlsx` fila 3 |
| 2 | Las horas del plan superan las disponibles del equipo (`plan_hours_exceed_capacity`) | El plan suma 2200 horas y el equipo tiene 2000: faltan 200. | `10-plan/plan_anual_2026.xlsx` · `00-referencia/equipo.xlsx` |

## El resultado

**Horas del plan:** 2200 · **Horas disponibles del equipo:** 2000.

| Trabajo | Temas | Horas |
|---|---|---|
| TR-01 · Inventarios de la mina | inventarios | 500 |
| TR-02 · Ciberseguridad de la mina | ciberseguridad, ti | 400 |
| TR-03 · Gestión ambiental | sancion_ambiental | 300 |
| TR-04 · Pagos a proveedores | proveedores, terceros | 300 |
| TR-06 · Nómina | nomina | 200 |
| TR-07 · Gobierno corporativo | gobierno | 500 |

Los requisitos temáticos de The IIA rigen desde estas fechas:
- Ciberseguridad: 2026-02-05
- Terceros: 2026-09-15
- Comportamiento Organizacional: 2026-12-15
- Resiliencia Organizacional: 2027-04-30
- Anticorrupción: 2027-11-23

**Lo que no se pudo procesar:** nada, todo lo que llegó se procesó.
**Las preguntas que hizo:** ninguna.
**Fuentes:** `00-referencia/equipo.xlsx`, `10-plan/plan_anual_2026.xlsx`, F-01, F-02.

La decisión sobre el plan es del responsable de auditoría con el consejo.

La corrida quedó registrada como `2026-11-24-plan-capacity-1`, con lo mostrado guardado en `corridas/salida-plan-capacity.md`. El motor reporta 11 hallazgos en esa corrida.

La aceptación de términos no hizo falta registrarla ahora: ya constaba aceptada con la versión 1.5.0, y el motor da los términos como vigentes.