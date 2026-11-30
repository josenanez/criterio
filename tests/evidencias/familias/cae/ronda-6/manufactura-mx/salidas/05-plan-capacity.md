# /criterio-audit-plan:plan-capacity 

Los términos de la versión 1.6 estaban vigentes y aceptados, así que no hizo falta registrar una aceptación nueva. El reporte de horas de noviembre de 2026 muestra dos señales, y la corrida quedó registrada.

# Las horas del plan · Manufacturas del Pacífico Sintéticas · periodo 2026-11

**Entidad:** Manufacturas del Pacífico Sintéticas (MPB160512QR8) · **Fecha de corte:** 2026-11-24 · **Procesado:** 2026-11-24 · **Agente:** Prudencia, versión 1.3.0 · **Comando:** `plan-capacity`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un trabajo de aseguramiento sobre ciberseguridad o terceros no lleva en su programa el requisito temático vigente (`topical_requirement_missing`) | TR-02 · Ciberseguridad de la planta: trabajo de aseguramiento sobre ciberseguridad que empieza el 2026-03-02, y el requisito temático de Ciberseguridad rige desde el 2026-02-05; su programa no lo lleva | — | — | — | `10-plan/plan_anual_2026.xlsx` fila 3 |
| 2 | Las horas del plan superan las horas disponibles del equipo en el periodo (`plan_hours_exceed_capacity`) | el plan suma 2200 horas y el equipo tiene 2000 disponibles en el periodo: faltan 200 | — | — | — | `10-plan/plan_anual_2026.xlsx` · `00-referencia/equipo.xlsx` |

## El resultado

**Horas del plan:** 2200 · **Horas disponibles del equipo:** 2000.

| Trabajo | Temas | Horas |
|---|---|---|
| TR-01 · Inventarios de planta | inventarios | 500.0 |
| TR-02 · Ciberseguridad de la planta | ciberseguridad, ti | 400.0 |
| TR-03 · Gestión ambiental | sancion_ambiental | 300.0 |
| TR-04 · Pagos a proveedores | proveedores, terceros | 300.0 |
| TR-06 · Nómina | nomina | 200.0 |
| TR-07 · Gobierno corporativo | gobierno | 500.0 |

Requisitos temáticos de The IIA y desde cuándo rigen: Ciberseguridad, 2026-02-05; Terceros, 2026-09-15; Comportamiento Organizacional, 2026-12-15; Resiliencia Organizacional, 2027-04-30; Anticorrupción, 2027-11-23.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-referencia/equipo.xlsx`
- `10-plan/plan_anual_2026.xlsx`
- Fuentes técnicas: F-01, F-02 (families/criterio-cae/FUENTES.es.md)

El motor escribió el reporte en `estado-auditoria/MPB160512QR8-manufacturas-del-pacifico-sinteticas/plan/2026-11/reporte-plan-capacity.md`. La salida que ve aquí quedó en `estado-auditoria/MPB160512QR8-manufacturas-del-pacifico-sinteticas/corridas/salida-plan-capacity.md`. La corrida se registró como `2026-11-24-plan-capacity-1`.

Dos notas sobre la ejecución:
- Creé por error una carpeta `corridas` vacía dentro de `.criterio/plan/MPB160512QR8/` y la borré. No dejó nada.
- La fecha del sistema es 2026-11-30. Usé `--today 2026-11-24`, como pidió, en las llamadas que lo aceptan.