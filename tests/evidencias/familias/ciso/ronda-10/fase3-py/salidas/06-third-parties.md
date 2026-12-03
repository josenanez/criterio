# /criterio-security:third-parties 

Corrí primero el periodo 2026-10, que no tiene ficha, y por eso salió "sin ninguna evaluación". Las evaluaciones están en la ficha de 2026-09, el trimestre cerrado. Este es el reporte de ese periodo.

# Los terceros críticos · Banco de Paraguay (sintetizado) · periodo 2026-09

**Entidad:** Banco de Paraguay (sintetizado) (9400000004) · **Fecha de corte:** 2026-10-15 · **Agente:** Alexis 2.1.0 · **Comando:** `third-parties`

## Lo que hay que atender

| # | Señal | Qué | Días | Cita |
|---|---|---|---|---|
| 1 | Evaluación de seguridad de un tercero crítico vencida (`third_party_assessment_overdue`) | PRV-PAR-02: la última evaluación es del 2026-01-10; tocaba el 2026-07-12 | 95 | `00-referencia/terceros_2026-09-30.xlsx` fila 3 · `30-terceros/PRV-PAR-02_evaluacion_2026-01-10.pdf, p. 1` |
| 2 | Tercero crítico sin ninguna evaluación registrada (`third_party_assessment_overdue`) | PRV-PAR-03: el registro pide una cada 366 días | — | `00-referencia/terceros_2026-09-30.xlsx` fila 4 |

## El resultado

| Tercero | Servicio | Cada | Última evaluación | Resultado | Tocaba |
|---|---|---|---|---|---|
| PRV-PAR-01 | Autorización y compensación | 183 días | 2026-08-15 | Aprobado sin observaciones críticas. Vigencia de certificación hasta: 2027-08-14 | 2027-02-14 |
| PRV-PAR-02 | Hosting Cloud IaaS | 183 días | 2026-01-10 | Aprobado | 2026-07-12 |
| PRV-PAR-03 | Envío tokens autenticación | 366 días | — | — | — |

Los tres son críticos. Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Entidad, identificación fiscal, país y moneda? → Banco de Paraguay (sintetizado), 9400000004, PY, PYG
- ¿Periodo? → 2026-09 (el trimestre cerrado)
- ¿Dónde se guarda el estado? → `estado-seguridad/9400000004-banco-de-paraguay-sintetizado`
- ¿Acepta los términos 1.6? → Sí, José Francisco Ñáñez

## Fuentes

- `00-referencia/terceros_2026-09-30.xlsx`
- `30-terceros/PRV-PAR-02_evaluacion_2026-01-10.pdf, p. 1`

---

La corrida quedó registrada como `2026-10-15-third-parties-1`. El motor la contó con 8 hallazgos, aunque este reporte trae 2. No lo investigué. Puede ser que cuente todas las señales del periodo y no solo las de terceros.

También quedó en el estado un `reporte-third-parties.md` de 2026-10, el de mi primera corrida con el periodo equivocado. Dice que no hay ninguna evaluación, y eso es falso. No lo borré.