# /criterio-audit-plan:plan-coverage 

Los términos estaban vigentes (versión 1.6, aceptación registrada en 1.5.0), así que no registré una aceptación nueva. No hubo preguntas.

# El plan contra los riesgos · Generadora Hidroeléctrica de Chiriquí Sintética · periodo 2026-11

**Lo que hay que atender**

| # | Señal | Qué | Cita |
|---|---|---|---|
| 1 | Riesgo alto sin trabajo en el plan | R-06 · Pérdida de información de clientes y proveedores: Crítico y ningún trabajo lo cubre (norma 9.4) | `10-plan/matriz_de_riesgos.xlsx` fila 7 |
| 2 | Unidad fuera de su ciclo | U-03 · Tesorería: último trabajo 2023-03-10, ciclo de 24 meses vencido el 2025-03-10 (624 días) y no está en el plan | `10-plan/universo_auditable.xlsx` fila 4 |
| 3 | Unidad fuera de su ciclo | U-10 · Subestaciones: sin trabajo registrado, no está en el plan, ciclo de 36 meses | `10-plan/universo_auditable.xlsx` fila 8 |
| 4 | Evaluación de riesgos vencida | Es del 2025-09-15 y tiene 435 días (70 sobre el año). La norma 9.4 pide al menos una vez al año. | `00-referencia/metodologia-de-auditoria.pdf` |
| 5 | Área no considerada | El plan no considera los programas de cumplimiento y ética ni dice por qué (norma 9.4) | `10-plan/plan_anual_2026.xlsx` |
| 6 | Área no considerada | El plan no considera el riesgo de fraude ni dice por qué (norma 9.4) | `10-plan/plan_anual_2026.xlsx` |

**El resultado**

| Riesgo | Calificación | Unidad | Alto | Trabajos que lo cubren |
|---|---|---|---|---|
| R-01 · Pérdida de inventario en la central de generación | Alto | U-01 | sí | TR-01 |
| R-02 · Ataque a los sistemas de control de la central de generación | Crítico | U-02 | sí | TR-02 |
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
| U-10 · Subestaciones | Bajo | — | 36 meses | — | — |

| Lo que el plan tiene que considerar (norma 9.4) | Considerado | Por qué no |
|---|---|---|
| El gobierno de TI | sí | — |
| El riesgo de fraude | no | — |
| Los programas de cumplimiento y ética | no | — |

**Última evaluación de riesgos:** 2025-09-15.

Qué se audita lo decide el responsable de auditoría con el consejo. Aquí solo se dice qué queda sin cubrir.

**Lo que no se pudo procesar:** todo lo que llegó se procesó.

**Fuentes:** `00-referencia/metodologia-de-auditoria.pdf`, `10-plan/matriz_de_riesgos.xlsx`, `10-plan/plan_anual_2026.xlsx`, `10-plan/universo_auditable.xlsx`.

La corrida quedó registrada como `2026-11-24-plan-coverage-1`. Lo mostrado está en `estado-auditoria/155756789-2-2016-generadora-hidroelectrica-de-chiriqui-sintetica/corridas/salida-plan-coverage.md`.