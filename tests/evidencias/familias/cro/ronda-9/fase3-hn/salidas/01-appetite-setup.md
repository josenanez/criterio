# /criterio-risk-appetite:appetite-setup riesgos/9500000005-banco-de-honduras-sintetizado

Soy Severo. Pongo cada exposición al lado de su límite y cada límite al lado de su dueño y su revisión; no apruebo excesos ni cambio límites.

**Carpeta:** encontré una sola candidata, `riesgos/9500000005-banco-de-honduras-sintetizado`, que tiene 00-marco/, 10-exposicion/, 20-indicadores/, 30-eventos/ y 40-actas/. Tomo esa. Sigue la estructura esperada: 13 documentos, ninguno fuera de lugar y todos legibles.

**Respuestas.** Nadie podía responder en esta sesión, así que cada una sale de lo que dijo la persona o de los documentos:
1. Entidad: Banco de Honduras (sintetizado), identificación fiscal 9500000005 (sintética), HN, en HNL.
2. Último periodo cerrado: 2026-09.
3. Plazo para reportar la exposición: 8 días, según la declaración (numeral 3), que los cuenta en días hábiles.
4. La junta revisa la declaración cada 12 meses (declaración, numeral 2).
5. Cada límite se revisa cada 12 meses (declaración, numeral 4). La tabla de límites trae la fecha de la última revisión, no la de la próxima.
6. Se publica en Rostrum: sí.
7. El estado se guarda en `estado-riesgos/9500000005-banco-de-honduras-sintetizado`.
8. Términos, versión 1.6:
   > Criterio entrega a la dirección análisis contrastado contra la evidencia: cada cifra, cada señal y cada vencimiento con la cita del documento del que sale. No sustituye el juicio de quien decide ni la asesoría profesional: la decisión, y su verificación, son de quien la firma. Procesa los documentos que usted le indique y dice lo que muestran; lo que se acordó fuera de ellos no lo conoce. Lo ejecuta un modelo de lenguaje (LLM), que puede equivocarse, y por eso ningún dato llega sin su fuente. Sus documentos se procesan en la infraestructura de la plataforma de IA donde lo ejecuta, no solo en su equipo. Cada versión se prueba antes de publicarse y su evidencia es pública; la garantía y la responsabilidad son las de la licencia Apache 2.0. Se acepta una vez y deja un comprobante en Markdown y PDF con su huella SHA-256; actualizar no pide aceptar de nuevo, salvo que estos términos cambien. Términos completos y nota legal: https://www.josenanez.com/es/agents/criterio-pmo/legal

   Los aceptó José Francisco Ñáñez el 2026-10-15.
9. Marca `_CRITERIO_RIESGOS.txt` en la carpeta: sí, es la respuesta que propuse.

También dejé en la configuración los plazos de la política de riesgo operacional, que usa Casandra (el otro agente, el de los indicadores y los eventos): los eventos se registran en 5 días hábiles, con los feriados 2026-09-15 y 2026-10-03, y dos eventos cuentan como repetidos si caen dentro de 30 días y tienen la misma causa.

**Quedó listo:**
- **Configuración:** `.criterio/apetito/9500000005/config.json`.
- **Marca:** en la carpeta de la entidad.
- **Comprobante de los términos:** `.criterio/terminos/aceptacion-criterio-risk-appetite-1.7.1-2026-10-15.md`, con su copia en `.pdf`.

**La ficha de 2026-09:**
- **Declaración:** la junta la revisó por última vez el 2026-02-18 (declaración, numeral 1).
- **Excesos aprobados por el comité:** dos, ambos de LIM-52. Uno vale hasta el 2026-08-30 (acta del 2026-06-30) y el otro hasta el 2026-10-10 (acta del 2026-09-30).
- **LIM-51:** el acta del 2026-09-30 dice que su exceso todavía no tiene aprobación formal, así que no lo registro como aprobado.

Antes del reporte, tres cosas:
- **El plazo se cuenta distinto.** La declaración da el plazo para reportar en días hábiles, pero el motor lo cuenta en días calendario, así que la fecha límite del reporte es más temprana que la del marco. Si un reporte llegó entre una fecha y otra, revisa antes de darlo por tardío.
- **Una fecha posterior al corte.** Operaciones aparece reportando con una fecha posterior a la fecha de corte de esta corrida. Conviene confirmar ese dato con el área.
- **Un límite con la revisión vencida.** El cálculo lo encontró, pero no sale en este reporte: lo muestra `/criterio-risk-appetite:framework-check`.

# Cada exposición contra su límite · Banco de Honduras (sintetizado) · periodo 2026-09

**Entidad:** Banco de Honduras (sintetizado) (9500000005) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Severo, versión 1.7.1 · **Comando:** `limit-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una exposición supera su límite y no tiene plan de acción ni aprobación del exceso (`limit_breached_without_plan`) | LIM-51 · Pérdida por fraude digital trimestral: la exposición de 2026-09 es 3,700,000 HNL y el límite máximo es 3,000,000; no hay plan de acción ni aprobación del exceso | 700,000.00 | Gerencia Digital | — | `00-marco/limites_2026-09-30.xlsx` fila 2 · `10-exposicion/exposicion_2026-09-30.xlsx` fila 5 |
| 2 | Una exposición sigue excedida y el plan de acción del exceso venció sin cerrarse (`breach_plan_overdue`) | LIM-52 · Pérdida por fallas de sistemas trimestral: la exposición de 2026-09 sigue excedida (2,300,000 frente a un límite máximo de 2,000,000) y PA-52 venció el 2026-10-10 sin cerrarse | 300,000.00 | Tecnología | 5 | `00-marco/limites_2026-09-30.xlsx` fila 3 · `10-exposicion/exposicion_2026-09-30.xlsx` fila 6 · `10-exposicion/planes_2026-09-30.xlsx` fila 3 |
| 3 | Un área reportó su exposición después del plazo que fija el marco (`exposure_report_late`) | LIM-52 · Pérdida por fallas de sistemas trimestral: Operaciones reportó su exposición de 2026-09 el 2026-10-16, y el marco da 8 días después del cierre: hasta el 2026-10-08 | — | Operaciones | 8 | `10-exposicion/exposicion_2026-09-30.xlsx` fila 6 |

## El resultado

**Plazo del marco para reportar:** 8 días después del cierre, hasta el 2026-10-08.

| Límite | Métrica | Límite | Exposición | Excedido | Plan o aprobación | Área | Reportó |
|---|---|---|---|---|---|---|---|
| LIM-51 | Pérdida por fraude digital trimestral | máximo 3,000,000 HNL | 3,700,000 | sí | — | Canales digitales | 2026-10-07 |
| LIM-52 | Pérdida por fallas de sistemas trimestral | máximo 2,000,000 HNL | 2,300,000 | sí | PA-52 · vence 2026-10-10 · Vencido · Comité de riesgos | Operaciones | 2026-10-16 |
| LIM-53 | Pérdida operativa en tesorería trimestral | máximo 1,250,000 HNL | 775,000 | no | — | Tesorería | 2026-10-06 |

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

**El reloj:** la tarea diaria (días hábiles a las 7:00) solo se crea con un sí explícito. En esta sesión no hay quien lo dé, así que no la creé. A mano se corre con `/criterio-risk-appetite:appetite-wake`.

**Cuándo vuelvo:** sin reloj.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.