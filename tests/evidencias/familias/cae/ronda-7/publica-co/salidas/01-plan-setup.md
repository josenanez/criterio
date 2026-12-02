# /criterio-audit-plan:plan-setup auditoria/899999432-instituto-departamental-de-fomento-sintetico

Prudencia quedó configurada para el Instituto Departamental de Fomento Sintético (899999432), con la aceptación de los términos registrada y el primer reporte de cobertura del plan hecho.

- **Configuración:** quedó en `.criterio/plan/899999432/config.json`. Los valores salen del estatuto y de la metodología de `00-referencia/`. Nadie respondió preguntas en esta sesión.
- **Términos:** quedó registrada la aceptación de José Francisco Ñáñez con fecha 2026-11-24. El comprobante está en `.criterio/terminos/aceptacion-criterio-audit-plan-1.5.0-2026-11-24.md` y en su `.pdf`.
- **Marca:** no dejé `_CRITERIO_AUDITORIA.txt` en la carpeta, porque nadie lo autorizó.
- **Reloj:** no dejé tarea programada, porque pide un sí explícito. A mano se corre con `/criterio-audit-plan:plan-wake`.
- **Ficha del periodo:** la única acta, `10-plan/actas/acta-07-2026.pdf`, aprueba cancelar el TR-05 y quedó registrada.

Este reporte solo cubre el plan contra los riesgos. Las demás señales del periodo las muestran `/criterio-audit-plan:plan-status`, `/criterio-audit-plan:plan-capacity` y `/criterio-audit-plan:quality-status`: el cambio al plan sin acta, el trabajo atrasado, las horas contra la capacidad, el requisito temático y la evaluación externa. El archivo `30-seguimiento/informe_contraloria_2026.pdf` iría en `20-trabajos/` según la estructura recomendada; no lo moví.

# El plan contra los riesgos · Instituto Departamental de Fomento Sintético · periodo 2026-11

**Entidad:** Instituto Departamental de Fomento Sintético (899999432) · **Fecha de corte:** 2026-11-24 · **Procesado:** 2026-11-24 · **Agente:** Prudencia, versión 1.5.0 · **Comando:** `plan-coverage`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un riesgo calificado alto o crítico en la matriz no tiene un trabajo en el plan dentro del ciclo de la metodología (`high_risk_not_covered`) | R-06 · Pérdida de información de los ciudadanos: calificado Crítico en la matriz y ningún trabajo del plan lo cubre (norma 9.4) | — | — | — | `10-plan/matriz_de_riesgos.xlsx` fila 7 |
| 2 | Una unidad del universo auditable pasó su ciclo de rotación sin un trabajo (`auditable_unit_overdue`) | U-03 · Tesorería: el último trabajo fue el 2023-03-10, su ciclo de 24 meses venció el 2025-03-10 y no está en el plan | — | — | 624 | `10-plan/universo_auditable.xlsx` fila 4 |
| 3 | Una unidad del universo auditable pasó su ciclo de rotación sin un trabajo (`auditable_unit_overdue`) | U-10 · Puntos de atención al ciudadano: no tiene un trabajo registrado y no está en el plan; su ciclo es de 36 meses | — | — | — | `10-plan/universo_auditable.xlsx` fila 8 |
| 4 | La evaluación de riesgos que sostiene el plan tiene más de un año (norma 9.4) (`risk_assessment_outdated`) | la evaluación de riesgos que sostiene el plan es del 2025-09-15: tiene 435 días, y la norma 9.4 la pide al menos una vez al año | — | — | 70 | `00-referencia/metodologia-de-auditoria.pdf` |
| 5 | El plan no considera el gobierno de TI, el riesgo de fraude o los programas de cumplimiento y ética, ni dice por qué (norma 9.4) (`plan_area_not_considered`) | el plan no considera los programas de cumplimiento y ética ni dice por qué (norma 9.4) | — | — | — | `10-plan/plan_anual_2026.xlsx` |
| 6 | El plan no considera el gobierno de TI, el riesgo de fraude o los programas de cumplimiento y ética, ni dice por qué (norma 9.4) (`plan_area_not_considered`) | el plan no considera el riesgo de fraude ni dice por qué (norma 9.4) | — | — | — | `10-plan/plan_anual_2026.xlsx` |

## El resultado

| Riesgo | Calificación | Unidad | Alto | Trabajos que lo cubren |
|---|---|---|---|---|
| R-01 · Giro de subsidios a beneficiarios que no cumplen | Alto | U-01 | sí | TR-01 |
| R-02 · Ataque a los trámites en línea | Crítico | U-02 | sí | TR-02 |
| R-03 · Fraude en pagos a proveedores | Alto | U-06 | sí | TR-04 |
| R-04 · Incumplimiento de la ley de transparencia | Crítico | U-05 | sí | TR-03 |
| R-05 · Error en la liquidación de nómina | Medio | U-04 | no | TR-06 |
| R-06 · Pérdida de información de los ciudadanos | Crítico | U-09 | sí | — |

| Unidad | Nivel | Último trabajo | Ciclo | Vence | En el plan |
|---|---|---|---|---|---|
| U-01 · Subsidios | Alto | 2025-10-15 | 12 meses | 2026-10-15 | TR-01 |
| U-02 · Tecnología | Alto | 2025-10-01 | 12 meses | 2026-10-01 | TR-02 |
| U-03 · Tesorería | Medio | 2023-03-10 | 24 meses | 2025-03-10 | — |
| U-04 · Nómina | Bajo | 2024-05-01 | 36 meses | 2027-05-01 | TR-06 |
| U-05 · Cumplimiento | Alto | 2025-12-01 | 12 meses | 2026-12-01 | TR-03 |
| U-06 · Proveedores | Medio | 2025-01-15 | 24 meses | 2027-01-15 | TR-04 |
| U-10 · Puntos de atención al ciudadano | Bajo | — | 36 meses | — | — |

| Lo que el plan tiene que considerar (norma 9.4) | Considerado | Por qué no |
|---|---|---|
| el gobierno de TI | sí | — |
| el riesgo de fraude | no | — |
| los programas de cumplimiento y ética | no | — |

**Última evaluación de riesgos:** 2025-09-15.

Qué se audita lo decide el responsable de auditoría con el consejo: aquí se dice qué queda sin cubrir.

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

**Cuándo vuelvo:** no hay tarea programada; Prudencia se corre a mano con `/criterio-audit-plan:plan-wake`. Esta corrida quedó registrada como `2026-11-24-plan-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.