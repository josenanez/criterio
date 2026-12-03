# /criterio-risk-appetite:appetite-setup riesgos/9400000004-banco-de-paraguay-sintetizado

Soy Severo. Pongo cada exposición al lado de su límite y cada límite al lado de su dueño y su revisión; no apruebo excesos ni cambio límites.

**La carpeta:** 1. `riesgos/9400000004-banco-de-paraguay-sintetizado`, con 00-marco/, 10-exposicion/, 20-indicadores/, 30-eventos/ y 40-actas/. Es la única candidata, así que la usé. Tiene 13 documentos, todos en su lugar y ninguno ilegible.

**Lo que tomé de los documentos y de tus respuestas:**
- **Entidad:** Banco de Paraguay (sintetizado), 9400000004 (sintética), PY, PYG. **Periodo:** 2026-09.
- **Plazo para reportar la exposición:** 8 días. ⚠️ La declaración (punto 3) y la normativa del BCP dicen **8 días hábiles**, pero el motor solo cuenta este plazo en días calendario, así que el plazo del reporte puede quedar antes del que fija el marco. Antes de tratar un reporte tardío como incumplimiento, hay que contarlo de nuevo en días hábiles.
- **Revisión de la declaración y de cada límite:** cada 12 meses (declaración, puntos 2 y 4).
- **Rostrum:** sí. **Estado:** `estado-riesgos/9400000004-banco-de-paraguay-sintetizado`.
- **Términos 1.6:** mostré el texto tal cual y quedaron aceptados por José Francisco Ñáñez el 2026-10-15. El comprobante está en `.criterio/terminos/aceptacion-criterio-risk-appetite-1.7.1-2026-10-15.md` y `.pdf`.
- **Marca `_CRITERIO_RIESGOS.txt`:** no la dejé, porque nadie la autorizó.

**Configuración:** `.criterio/apetito/9400000004/config.json`. El motor la validó sin problemas.

**La ficha de 2026-09:**
- La declaración, revisada por la junta el 2026-02-18.
- Dos aprobaciones del exceso de LIM-42: una en el acta del 2026-06-30 (hasta 2026-08-30) y otra en la del 2026-09-30 (hasta 2026-10-10).
- El acta de septiembre dice que el exceso de LIM-41 no tiene aprobación formal, así que no lo registré como aprobado.

Además de lo que trae el reporte, el motor encontró 1 límite con la revisión vencida; esa señal la muestra framework-check. Operaciones reportó el 2026-10-16, que es posterior a la fecha de esta prueba (2026-10-15). Conviene confirmar esa fecha en la exportación.

---

# Cada exposición contra su límite · Banco de Paraguay (sintetizado) · periodo 2026-09

**Entidad:** Banco de Paraguay (sintetizado) (9400000004) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Severo, versión 1.7.1 · **Comando:** `limit-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una exposición supera su límite y no tiene plan de acción ni aprobación del exceso (`limit_breached_without_plan`) | LIM-41 · Pérdida por fraude digital trimestral: la exposición de 2026-09 es 1,036,000,000 PYG y el límite máximo es 840,000,000; no hay plan de acción ni aprobación del exceso | 196.000.000,00 | Gerencia Digital | — | `00-marco/limites_2026-09-30.xlsx` fila 2 · `10-exposicion/exposicion_2026-09-30.xlsx` fila 5 |
| 2 | Una exposición sigue excedida y el plan de acción del exceso venció sin cerrarse (`breach_plan_overdue`) | LIM-42 · Pérdida por fallas de sistemas trimestral: la exposición de 2026-09 sigue excedida (644,000,000 frente a un límite máximo de 560,000,000) y PA-42 venció el 2026-10-10 sin cerrarse | 84.000.000,00 | Tecnología | 5 | `00-marco/limites_2026-09-30.xlsx` fila 3 · `10-exposicion/exposicion_2026-09-30.xlsx` fila 6 · `10-exposicion/planes_2026-09-30.xlsx` fila 3 |
| 3 | Un área reportó su exposición después del plazo que fija el marco (`exposure_report_late`) | LIM-42 · Pérdida por fallas de sistemas trimestral: Operaciones reportó su exposición de 2026-09 el 2026-10-16, y el marco da 8 días después del cierre: hasta el 2026-10-08 | — | Operaciones | 8 | `10-exposicion/exposicion_2026-09-30.xlsx` fila 6 |

## El resultado

**Plazo del marco para reportar:** 8 días después del cierre, hasta el 2026-10-08.

| Límite | Métrica | Límite | Exposición | Excedido | Plan o aprobación | Área | Reportó |
|---|---|---|---|---|---|---|---|
| LIM-41 | Pérdida por fraude digital trimestral | máximo 840,000,000 PYG | 1,036,000,000 | sí | — | Canales digitales | 2026-10-07 |
| LIM-42 | Pérdida por fallas de sistemas trimestral | máximo 560,000,000 PYG | 644,000,000 | sí | PA-42 · vence 2026-10-10 · Vencido · Comité de riesgos | Operaciones | 2026-10-16 |
| LIM-43 | Pérdida operativa en tesorería trimestral | máximo 350,000,000 PYG | 217,000,000 | no | — | Tesorería | 2026-10-06 |

Qué se hace con un exceso lo deciden el comité y la junta: aquí se dice cuál no tiene plan ni aprobación.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-marco/limites_2026-09-30.xlsx`
- `10-exposicion/exposicion_2026-09-30.xlsx`
- `10-exposicion/planes_2026-09-30.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cro/FUENTES.es.md)

---

**Cuándo vuelvo:** sin reloj. No creé ninguna tarea programada porque en esta sesión nadie la autorizó. A mano se corre con `/criterio-risk-appetite:appetite-wake`.

La corrida quedó registrada como `2026-10-15-appetite-setup-1`, con 4 hallazgos.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.