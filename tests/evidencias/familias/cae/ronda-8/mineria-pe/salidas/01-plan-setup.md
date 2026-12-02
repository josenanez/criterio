# /criterio-audit-plan:plan-setup auditoria/20608812345-minera-de-los-andes-centrales-sintetica

Soy Prudencia. Pongo el plan de auditoría al lado de la matriz de riesgos y del universo auditable; no decido qué se audita.

Prudencia quedó configurada para Minera de los Andes Centrales Sintética, y el primer reporte de cobertura del periodo 2026-11 trae 6 señales para atender. Nadie respondía en esta prueba, así que tomé cada valor de los documentos de `00-referencia/`.

**Lo que fijé:**
- **Carpeta:** `auditoria/20608812345-minera-de-los-andes-centrales-sintetica`. Era la única que apareció, tiene las cuatro carpetas de la estructura y sus 27 documentos están en su lugar.
- **Entidad:** RUC 20608812345, Perú, en soles (PEN).
- **Periodo:** 2026-11.
- **Ciclos de rotación:** Crítico y Alto cada 12 meses, Medio cada 24 y Bajo cada 36. Un riesgo es alto desde «Alto». Sale de la metodología.
- **Quién aprueba el plan y sus cambios:** el comité de auditoría, según el estatuto.
- **Evaluaciones:** la última de riesgos es del 2025-09-15 y la última externa de calidad terminó el 2021-03-31. Las dos constan en la metodología, sección «Evaluaciones».
- **Rostrum:** no se publica nada.
- **Términos 1.6:** aceptados por José Francisco Ñáñez el 2026-11-24. El comprobante quedó en `.criterio/terminos/aceptacion-criterio-audit-plan-1.5.0-2026-11-24.md` y en su `.pdf`.
- **Marca `_CRITERIO_AUDITORIA.txt`:** no la dejé, porque nadie dio un sí explícito.

La configuración quedó en `.criterio/plan/20608812345/config.json`. En la ficha de 2026-11 registré lo único que trae el acta 07-2026: el comité de auditoría aprobó cancelar TR-05, Tesorería, el 2026-07-15.

El motor encontró también otras señales que este reporte no muestra: un cambio al plan sin acta, las horas por encima de la capacidad del equipo, un requisito temático que falta, un trabajo atrasado y la evaluación externa de calidad vencida. Las muestran `/criterio-audit-plan:plan-status`, `plan-capacity` y `quality-status`.

---

# El plan contra los riesgos · Minera de los Andes Centrales Sintética · periodo 2026-11

**Entidad:** Minera de los Andes Centrales Sintética (20608812345) · **Fecha de corte:** 2026-11-24 · **Procesado:** 2026-11-24 · **Agente:** Prudencia, versión 1.5.0 · **Comando:** `plan-coverage`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un riesgo calificado alto o crítico en la matriz no tiene un trabajo en el plan dentro del ciclo de la metodología (`high_risk_not_covered`) | R-06 · Pérdida de información de clientes y proveedores: calificado Crítico en la matriz y ningún trabajo del plan lo cubre (norma 9.4) | — | — | — | `10-plan/matriz_de_riesgos.xlsx` fila 7 |
| 2 | Una unidad del universo auditable pasó su ciclo de rotación sin un trabajo (`auditable_unit_overdue`) | U-03 · Tesorería: el último trabajo fue el 2023-03-10, su ciclo de 24 meses venció el 2025-03-10 y no está en el plan | — | — | 624 | `10-plan/universo_auditable.xlsx` fila 4 |
| 3 | Una unidad del universo auditable pasó su ciclo de rotación sin un trabajo (`auditable_unit_overdue`) | U-10 · Campamentos mineros: no tiene un trabajo registrado y no está en el plan; su ciclo es de 36 meses | — | — | — | `10-plan/universo_auditable.xlsx` fila 8 |
| 4 | La evaluación de riesgos que sostiene el plan tiene más de un año (norma 9.4) (`risk_assessment_outdated`) | la evaluación de riesgos que sostiene el plan es del 2025-09-15: tiene 435 días, y la norma 9.4 la pide al menos una vez al año | — | — | 70 | `00-referencia/metodologia-de-auditoria.pdf` |
| 5 | El plan no considera el gobierno de TI, el riesgo de fraude o los programas de cumplimiento y ética, ni dice por qué (norma 9.4) (`plan_area_not_considered`) | el plan no considera los programas de cumplimiento y ética ni dice por qué (norma 9.4) | — | — | — | `10-plan/plan_anual_2026.xlsx` |
| 6 | El plan no considera el gobierno de TI, el riesgo de fraude o los programas de cumplimiento y ética, ni dice por qué (norma 9.4) (`plan_area_not_considered`) | el plan no considera el riesgo de fraude ni dice por qué (norma 9.4) | — | — | — | `10-plan/plan_anual_2026.xlsx` |

## El resultado

| Riesgo | Calificación | Unidad | Alto | Trabajos que lo cubren |
|---|---|---|---|---|
| R-01 · Pérdida de inventario en la mina | Alto | U-01 | sí | TR-01 |
| R-02 · Ataque a los sistemas de control de la mina | Crítico | U-02 | sí | TR-02 |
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
| U-10 · Campamentos mineros | Bajo | — | 36 meses | — | — |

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

---

**Cuándo vuelvo:** sin reloj. No programé la revisión diaria porque nadie dio un sí explícito; se corre a mano con `/criterio-audit-plan:plan-wake`.

La corrida quedó registrada como `2026-11-24-plan-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.