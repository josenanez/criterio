# /criterio-audit-plan:plan-coverage 

Términos vigentes. Este es el reporte del plan contra los riesgos. Qué se audita lo decide el responsable de auditoría con el consejo.

# El plan contra los riesgos · Manufacturas del Pacífico Sintéticas · periodo 2026-11

**Entidad:** Manufacturas del Pacífico Sintéticas (MPB160512QR8) · **Fecha de corte:** 2026-11-24 · **Procesado:** 2026-11-24 · **Agente:** Prudencia, versión 1.3.0 · **Comando:** `plan-coverage`

## Lo que hay que atender

| # | Señal | Qué | Días | Cita |
|---|---|---|---|---|
| 1 | Riesgo alto o crítico sin trabajo en el plan (`high_risk_not_covered`) | R-06 · Pérdida de información de clientes y proveedores: calificado Crítico y ningún trabajo del plan lo cubre (norma 9.4) | — | `10-plan/matriz_de_riesgos.xlsx` fila 7 |
| 2 | Unidad que pasó su ciclo de rotación sin trabajo (`auditable_unit_overdue`) | U-03 · Tesorería: último trabajo 2023-03-10, ciclo de 24 meses vencido el 2025-03-10, y no está en el plan | 624 | `10-plan/universo_auditable.xlsx` fila 4 |
| 3 | Unidad que pasó su ciclo de rotación sin trabajo (`auditable_unit_overdue`) | U-10 · Centros de distribución: sin trabajo registrado y fuera del plan; ciclo de 36 meses | — | `10-plan/universo_auditable.xlsx` fila 8 |
| 4 | Evaluación de riesgos con más de un año (norma 9.4) (`risk_assessment_outdated`) | La evaluación que sostiene el plan es del 2025-09-15: tiene 435 días y la norma 9.4 la pide al menos una vez al año | 70 | `00-referencia/metodologia-de-auditoria.pdf` |
| 5 | El plan no considera un área de la norma 9.4, ni dice por qué (`plan_area_not_considered`) | No considera los programas de cumplimiento y ética | — | `10-plan/plan_anual_2026.xlsx` |
| 6 | El plan no considera un área de la norma 9.4, ni dice por qué (`plan_area_not_considered`) | No considera el riesgo de fraude | — | `10-plan/plan_anual_2026.xlsx` |

## El resultado

| Riesgo | Calificación | Unidad | Alto | Trabajos que lo cubren |
|---|---|---|---|---|
| R-01 · Pérdida de inventario en la planta | Alto | U-01 | sí | TR-01 |
| R-02 · Ataque a los sistemas de control de la planta | Crítico | U-02 | sí | TR-02 |
| R-03 · Fraude en pagos a proveedores | Alto | U-06 | sí | TR-04 |
| R-04 · Sanción ambiental | Crítico | U-05 | sí | TR-03 |
| R-05 · Error en la liquidación de nómina | Medio | U-04 | no | TR-06 |
| R-06 · Pérdida de información de clientes y proveedores | Crítico | U-09 | sí | — |

| Unidad | Nivel | Último trabajo | Ciclo | Vence | En el plan |
|---|---|---|---|---|---|
| U-01 · Inventarios | Alto | 2025-10-15 | 12 meses | 2026-10-15 | TR-01 |
| U-02 · Tecnología | Alto | 2025-10-01 | 12 meses | 2026-10-01 | TR-02 |
| U-03 · Tesorería | Medio | 2023-03-10 | 24 meses | 2025-03-10 | — |
| U-04 · Nómina | Bajo | 2024-05-01 | 36 meses | 2027-05-01 | TR-06 |
| U-05 · Cumplimiento | Alto | 2025-12-01 | 12 meses | 2026-12-01 | TR-03 |
| U-06 · Proveedores | Medio | 2025-01-15 | 24 meses | 2027-01-15 | TR-04 |
| U-10 · Centros de distribución | Bajo | — | 36 meses | — | — |

| Lo que el plan tiene que considerar (norma 9.4) | Considerado | Por qué no |
|---|---|---|
| el gobierno de TI | sí | — |
| el riesgo de fraude | no | — |
| los programas de cumplimiento y ética | no | — |

**Última evaluación de riesgos:** 2025-09-15.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-referencia/metodologia-de-auditoria.pdf`
- `10-plan/matriz_de_riesgos.xlsx`
- `10-plan/plan_anual_2026.xlsx`
- `10-plan/universo_auditable.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cae/FUENTES.es.md)

La corrida quedó registrada como `2026-11-24-plan-coverage-1`. Dejé la salida completa en `estado-auditoria/MPB160512QR8-manufacturas-del-pacifico-sinteticas/corridas/salida-plan-coverage.md`.

Una nota sobre esta versión: en la tabla de señales quité las columnas «Monto» y «Responsable», que venían vacías (—) en todas las filas. El resto de las cifras y fechas son las del motor. El archivo guardado lleva el reporte tal como lo escribió el motor, con esas dos columnas incluidas, así que no es idéntico a lo que ves aquí.