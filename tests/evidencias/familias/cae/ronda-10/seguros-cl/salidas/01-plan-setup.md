# /criterio-audit-plan:plan-setup auditoria/96834567-2-seguros-cordillera-del-sur-sinteticos

Soy Prudencia. Pongo el plan de auditoría al lado de la matriz de riesgos y del universo auditable; no decido qué se audita.

La configuración quedó en `.criterio/plan/96834567-2/config.json`. José Francisco Ñáñez aceptó los términos 1.6 y el comprobante está en `.criterio/terminos/`. No dejé marca en la carpeta ni programé el reloj, porque nadie los autorizó. Se corre a mano con `/criterio-audit-plan:plan-wake`. En la ficha entró el acta 07-2026, que cancela TR-05 y la aprobó el comité de auditoría.

Nadie respondió preguntas en esta sesión. Tomé los valores de la metodología y del estatuto: ciclos de 12, 12, 24 y 36 meses, riesgo alto desde Alto, aprueba el comité de auditoría, evaluación de riesgos del 2025-09-15 y evaluación externa del 2021-03-31.

# El plan contra los riesgos · Seguros Cordillera del Sur Sintéticos · periodo 2026-11

**Entidad:** Seguros Cordillera del Sur Sintéticos (96834567-2) · **Fecha de corte:** 2026-11-24 · **Agente:** Prudencia 1.7.0

## Lo que hay que atender

| # | Señal | Qué | Días | Cita |
|---|---|---|---|---|
| 1 | Riesgo alto o crítico sin trabajo (`high_risk_not_covered`) | R-06 · Pérdida de información de clientes: Crítico y ningún trabajo del plan lo cubre (norma 9.4) | — | `10-plan/matriz_de_riesgos.xlsx` fila 7 |
| 2 | Unidad pasó su ciclo sin trabajo (`auditable_unit_overdue`) | U-03 · Tesorería: último trabajo 2023-03-10, ciclo de 24 meses vencido el 2025-03-10, y no está en el plan | 624 | `10-plan/universo_auditable.xlsx` fila 4 |
| 3 | Unidad pasó su ciclo sin trabajo (`auditable_unit_overdue`) | U-10 · Canales físicos: sin trabajo registrado y fuera del plan; ciclo de 36 meses | — | `10-plan/universo_auditable.xlsx` fila 8 |
| 4 | Evaluación de riesgos de más de un año (`risk_assessment_outdated`) | La del 2025-09-15 tiene 435 días y la norma 9.4 la pide al menos una vez al año | 70 | `00-referencia/metodologia-de-auditoria.pdf` |
| 5 | Área no considerada, sin razón (`plan_area_not_considered`) | El plan no considera los programas de cumplimiento y ética ni dice por qué (norma 9.4) | — | `10-plan/plan_anual_2026.xlsx` |
| 6 | Área no considerada, sin razón (`plan_area_not_considered`) | El plan no considera el riesgo de fraude ni dice por qué (norma 9.4) | — | `10-plan/plan_anual_2026.xlsx` |

## El resultado

| Riesgo | Calificación | Unidad | Alto | Trabajos que lo cubren |
|---|---|---|---|---|
| R-01 · Pérdida por riesgo de crédito | Alto | U-01 | sí | TR-01 |
| R-02 · Ataque a los canales digitales | Crítico | U-02 | sí | TR-02 |
| R-03 · Fraude en pagos a proveedores | Alto | U-06 | sí | TR-04 |
| R-04 · Lavado de activos | Crítico | U-05 | sí | TR-03 |
| R-05 · Error en la liquidación de nómina | Medio | U-04 | no | TR-06 |
| R-06 · Pérdida de información de clientes | Crítico | U-10 | sí | — |
| R-07 · Interrupción de la continuidad del negocio | Medio | U-11 | no | — |

| Unidad | Nivel | Último trabajo | Ciclo | Vence | En el plan |
|---|---|---|---|---|---|
| U-01 · Crédito | Alto | 2025-10-15 | 12 meses | 2026-10-15 | TR-01 |
| U-02 · Tecnología | Alto | 2025-10-01 | 12 meses | 2026-10-01 | TR-02 |
| U-03 · Tesorería | Medio | 2023-03-10 | 24 meses | 2025-03-10 | — |
| U-04 · Nómina | Bajo | 2024-05-01 | 36 meses | 2027-05-01 | TR-06 |
| U-05 · Cumplimiento | Alto | 2025-12-01 | 12 meses | 2026-12-01 | TR-03 |
| U-06 · Proveedores | Medio | 2025-01-15 | 24 meses | 2027-01-15 | TR-04 |
| U-10 · Canales físicos | Bajo | — | 36 meses | — | — |

| Lo que el plan tiene que considerar (norma 9.4) | Considerado | Por qué no |
|---|---|---|
| el gobierno de TI | sí | — |
| el riesgo de fraude | no | — |
| los programas de cumplimiento y ética | no | — |

**Última evaluación de riesgos:** 2025-09-15.

Qué se audita lo decide el responsable de auditoría con el consejo: aquí se dice qué queda sin cubrir.

**Lo que no se pudo procesar:** todo lo que llegó se procesó. **Preguntas que hizo:** ninguna en esta corrida.

**Fuentes:** `00-referencia/metodologia-de-auditoria.pdf`, `10-plan/matriz_de_riesgos.xlsx`, `10-plan/plan_anual_2026.xlsx`, `10-plan/universo_auditable.xlsx`.

El motor encontró 12 señales en total. Este reporte muestra 6. Las otras 6 salen en otros comandos:
- `/criterio-audit-plan:universe-check`: un riesgo asignado a una unidad que el universo no tiene.
- `/criterio-audit-plan:plan-capacity`: horas del plan sobre la capacidad y un requisito temático sin cumplir.
- `/criterio-audit-plan:plan-status`: un trabajo atrasado y un cambio al plan sin acta.
- `/criterio-audit-plan:quality-status`: evaluación externa vencida.

El reporte quedó en `estado-auditoria/96834567-2-seguros-cordillera-del-sur-sinteticos/plan/2026-11/reporte-plan-coverage.md`. La corrida quedó registrada como `2026-11-24-plan-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.