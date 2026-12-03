# /criterio-risk-appetite:appetite-setup riesgos/9100000001-banco-de-argentina-sintetizado

Severo quedó instalado sobre Banco de Argentina (sintetizado). El primer reporte de límites marca tres puntos para el comité de riesgos.

**Respuestas que tomé** (sin preguntas, porque esta prueba no tiene interfaz):
- **Entidad:** Banco de Argentina (sintetizado), identificación fiscal 9100000001 (sintética), en ARS.
- **País:** registré AR, no GT como decía tu respuesta. La declaración, la política, la normativa (Comunicación BCRA A 5398) y la moneda son todas de Argentina. Si de verdad es GT, hay que cambiarlo en la configuración.
- **Periodo:** 2026-09.
- **Plazos de la declaración de `00-marco`:**
  - La junta revisa la declaración cada 12 meses; la última revisión fue el 2026-02-18.
  - Cada límite se revisa cada 12 meses.
  - Las áreas reportan su exposición 8 días hábiles después del corte. **El motor no puede contar ese plazo en días hábiles: lo cuenta como 8 días calendario.**
- **Rostrum:** sí se publica.
- **Estado:** queda en `estado-riesgos/9100000001-banco-de-argentina-sintetizado`.
- **Marca `_CRITERIO_RIESGOS.txt`:** no la dejé.

**Términos:** te los mostré tal cual y quedaron aceptados por José Francisco Ñáñez. El comprobante está en `.criterio/terminos/aceptacion-criterio-risk-appetite-1.8.0-2026-10-15.md` y su `.pdf`.

**Ficha 2026-09:** lleva la declaración con su última revisión por la junta y las aprobaciones del exceso de LIM-12 de las actas de junio y septiembre. El acta de septiembre dice que el exceso de LIM-11 no tiene aprobación formal, así que no la registré como aprobación.

**Antes del reporte:**
- El reporte de Operaciones tiene fecha posterior a la fecha de corte de la prueba. Conviene confirmar ese dato en la exportación.
- El cálculo también encontró un límite con la revisión vencida. Ese lo detalla `/criterio-risk-appetite:framework-check`.

---

# Cada exposición contra su límite · Banco de Argentina (sintetizado) · periodo 2026-09

**Entidad:** Banco de Argentina (sintetizado) (9100000001) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Severo, versión 1.8.0 · **Comando:** `limit-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una exposición supera su límite y no tiene plan de acción ni aprobación del exceso (`limit_breached_without_plan`) | LIM-11 · Pérdida por fraude digital trimestral: la exposición de 2026-09 es 148,000,000 ARS y el límite máximo es 120,000,000; no hay plan de acción ni aprobación del exceso | 28.000.000,00 | Gerencia Digital | — | `00-marco/limites_2026-09-30.xlsx` fila 2 · `10-exposicion/exposicion_2026-09-30.xlsx` fila 5 |
| 2 | Una exposición sigue excedida y el plan de acción del exceso venció sin cerrarse (`breach_plan_overdue`) | LIM-12 · Pérdida por fallas de sistemas trimestral: la exposición de 2026-09 sigue excedida (92,000,000 frente a un límite máximo de 80,000,000) y PA-12 venció el 2026-10-10 sin cerrarse | 12.000.000,00 | Tecnología | 5 | `00-marco/limites_2026-09-30.xlsx` fila 3 · `10-exposicion/exposicion_2026-09-30.xlsx` fila 6 · `10-exposicion/planes_2026-09-30.xlsx` fila 3 |
| 3 | Un área reportó su exposición después del plazo que fija el marco (`exposure_report_late`) | LIM-12 · Pérdida por fallas de sistemas trimestral: Operaciones reportó su exposición de 2026-09 el 2026-10-16, y el marco da 8 días después del cierre: hasta el 2026-10-08 | — | Operaciones | 8 | `10-exposicion/exposicion_2026-09-30.xlsx` fila 6 |

## El resultado

**Plazo del marco para reportar:** 8 días después del cierre, hasta el 2026-10-08.

| Límite | Métrica | Límite | Exposición | Excedido | Plan o aprobación | Área | Reportó |
|---|---|---|---|---|---|---|---|
| LIM-11 | Pérdida por fraude digital trimestral | máximo 120,000,000 ARS | 148,000,000 | sí | — | Canales digitales | 2026-10-07 |
| LIM-12 | Pérdida por fallas de sistemas trimestral | máximo 80,000,000 ARS | 92,000,000 | sí | PA-12 · vence 2026-10-10 · Vencido · Comité de riesgos | Operaciones | 2026-10-16 |
| LIM-13 | Pérdida operativa en tesorería trimestral | máximo 50,000,000 ARS | 31,000,000 | no | — | Tesorería | 2026-10-06 |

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

**Cuándo vuelvo:** sin reloj. Una tarea programada necesita un sí explícito y en esta prueba nadie lo dio. Para correrlo a mano: `/criterio-risk-appetite:appetite-wake`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.

La corrida quedó registrada como `2026-10-15-appetite-setup-1`, y lo que mostré está en `estado-riesgos/9100000001-banco-de-argentina-sintetizado/corridas/salida-appetite-setup.md`.