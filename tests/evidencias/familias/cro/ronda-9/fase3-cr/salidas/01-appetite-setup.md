# /criterio-risk-appetite:appetite-setup riesgos/9300000003-banco-de-costa-rica-sintetizado

Soy Severo. Pongo cada exposición al lado de su límite y cada límite al lado de su dueño y su revisión; no apruebo excesos ni cambio límites.

**Carpeta:** había una sola candidata, `riesgos/9300000003-banco-de-costa-rica-sintetizado`, que tiene 00-marco/, 10-exposicion/, 20-indicadores/, 30-eventos/ y 40-actas/. La tomé. Tiene 13 documentos, todos en su lugar.

**Respuestas**, una línea por pregunta, sacadas de los documentos o de lo que dijo la persona:
- **Entidad:** Banco de Costa Rica (sintetizado), 9300000003 (sintética), CR, en CRC.
- **Periodo:** 2026-09, el trimestre cerrado.
- **Plazo para reportar la exposición:** 8 días (declaración, punto 3; Acuerdo SUGEF 2-10, art. 9).
  - ⚠️ El marco da ese plazo en **días hábiles**, pero el motor cuenta `report_days` en días calendario. Lo dejé en 8, así que puede marcar como tarde un reporte que está dentro del plazo hábil. Hay que confirmarlo.
- **Revisiones:** la junta revisa la declaración cada 12 meses y cada límite se revisa cada 12 meses (declaración, puntos 2 y 4).
- **Rostrum:** sí se publica.
- **Estado:** `estado-riesgos/9300000003-banco-de-costa-rica-sintetizado`.
- **Términos (1.6):** se mostró el texto tal cual y los aceptó José Francisco Ñáñez el 2026-10-15.
- **Marca `_CRITERIO_RIESGOS.txt`:** no la dejé, porque nadie la autorizó.

**Configuración:** quedó en `.criterio/apetito/9300000003/config.json`.

**Comprobante de los términos:** `.criterio/terminos/aceptacion-criterio-risk-appetite-1.7.1-2026-10-15.md` y su `.pdf`.

**Ficha 2026-09:**
- **La declaración:** la junta la revisó el 2026-02-18.
- **Dos excesos aprobados de LIM-32:**
  - Acta del 2026-06-30: aprobado hasta el 2026-08-30.
  - Acta del 2026-09-30: aprobado hasta el 2026-10-10.
- **LIM-31:** el acta del 2026-09-30 dice que su exceso no tiene aprobación formal, así que no lo registré como aprobado.

El cálculo dejó además una señal de `framework-check`: un límite con la revisión vencida. Se ve con `/criterio-risk-appetite:framework-check`.

# Cada exposición contra su límite · Banco de Costa Rica (sintetizado) · periodo 2026-09

**Entidad:** Banco de Costa Rica (sintetizado) (9300000003) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Severo, versión 1.7.1 · **Comando:** `limit-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una exposición supera su límite y no tiene plan de acción ni aprobación del exceso (`limit_breached_without_plan`) | LIM-31 · Pérdida por fraude digital trimestral: la exposición de 2026-09 es 74,000,000 CRC y el límite máximo es 60,000,000; no hay plan de acción ni aprobación del exceso | 14.000.000,00 | Gerencia Digital | — | `00-marco/limites_2026-09-30.xlsx` fila 2 · `10-exposicion/exposicion_2026-09-30.xlsx` fila 5 |
| 2 | Una exposición sigue excedida y el plan de acción del exceso venció sin cerrarse (`breach_plan_overdue`) | LIM-32 · Pérdida por fallas de sistemas trimestral: la exposición de 2026-09 sigue excedida (46,000,000 frente a un límite máximo de 40,000,000) y PA-32 venció el 2026-10-10 sin cerrarse | 6.000.000,00 | Tecnología | 5 | `00-marco/limites_2026-09-30.xlsx` fila 3 · `10-exposicion/exposicion_2026-09-30.xlsx` fila 6 · `10-exposicion/planes_2026-09-30.xlsx` fila 3 |
| 3 | Un área reportó su exposición después del plazo que fija el marco (`exposure_report_late`) | LIM-32 · Pérdida por fallas de sistemas trimestral: Operaciones reportó su exposición de 2026-09 el 2026-10-16, y el marco da 8 días después del cierre: hasta el 2026-10-08 | — | Operaciones | 8 | `10-exposicion/exposicion_2026-09-30.xlsx` fila 6 |

## El resultado

**Plazo del marco para reportar:** 8 días después del cierre, hasta el 2026-10-08.

| Límite | Métrica | Límite | Exposición | Excedido | Plan o aprobación | Área | Reportó |
|---|---|---|---|---|---|---|---|
| LIM-31 | Pérdida por fraude digital trimestral | máximo 60,000,000 CRC | 74,000,000 | sí | — | Canales digitales | 2026-10-07 |
| LIM-32 | Pérdida por fallas de sistemas trimestral | máximo 40,000,000 CRC | 46,000,000 | sí | PA-32 · vence 2026-10-10 · Vencido · Comité de riesgos | Operaciones | 2026-10-16 |
| LIM-33 | Pérdida operativa en tesorería trimestral | máximo 25,000,000 CRC | 15,500,000 | no | — | Tesorería | 2026-10-06 |

Qué se hace con un exceso lo deciden el comité y la junta: aquí se dice cuál no tiene plan ni aprobación.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Cuál es la entidad, su identificación fiscal, el país y la moneda? → Banco de Costa Rica (sintetizado), 9300000003 (sintética: la exportación no la trae), CR, CRC
- ¿Cuál es el último periodo cerrado? → 2026-09 (el trimestre cerrado; los cortes son trimestrales, junio y septiembre)
- ¿Cuántos días después del cierre tienen las áreas para reportar su exposición? → 8, según la declaración (punto 3) y la normativa (Acuerdo SUGEF 2-10, art. 9), que los dicen en días hábiles; el motor los cuenta como días calendario
- ¿Cada cuántos meses revisa la junta la declaración y cada cuántos se revisa un límite? → 12 y 12, según la declaración (puntos 2 y 4)
- ¿Se publica en Rostrum? → Sí
- ¿Dónde se guarda el estado? → estado-riesgos/9300000003-banco-de-costa-rica-sintetizado
- ¿Acepta los términos? → Sí: José Francisco Ñáñez, 2026-10-15

## Fuentes

- `00-marco/limites_2026-09-30.xlsx`
- `10-exposicion/exposicion_2026-09-30.xlsx`
- `10-exposicion/planes_2026-09-30.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cro/FUENTES.es.md)

**Cuándo vuelvo:** sin reloj, porque es una sesión de prueba y nadie puede autorizar la tarea programada. Se corre a mano con `/criterio-risk-appetite:appetite-wake`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.

---

La corrida quedó registrada como `2026-10-15-appetite-setup-1`, con la salida en `estado-riesgos/9300000003-banco-de-costa-rica-sintetizado/corridas/salida-appetite-setup.md`.

Dos cosas pasaron por el camino:
- **El motor falló una vez al armar el reporte.** Yo había escrito las preguntas de la ficha como texto suelto y el motor las espera como `{question, answer}`. Las corregí, volví a calcular y entonces salió el reporte.
- **El motor no cuenta días hábiles para el plazo de reporte.** Solo los admite para registrar eventos. Por eso el "8" de la columna Días y la fecha 2026-10-08 están contados en días calendario, no como dice el marco.