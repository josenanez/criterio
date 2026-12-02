# /criterio-risk-appetite:appetite-setup riesgos/900555476-minera-del-nordeste-antioqueno-sintetica

Soy Severo. Pongo cada exposición al lado de su límite y cada límite al lado de su dueño y su revisión; no apruebo excesos ni cambio límites.

**Carpeta:** encontré una sola, `riesgos/900555476-minera-del-nordeste-antioqueno-sintetica`, con `00-marco/`, `10-exposicion/`, `20-indicadores/`, `30-eventos/` y `40-actas/`. La usé. Tiene 11 documentos y todos están en su lugar.

**Respuestas que tomé de los documentos (en esta prueba nadie contesta, así que no se hizo ninguna pregunta):**
- **Entidad:** Minera del Nordeste Antioqueño Sintética, NIT 900555476, Colombia (COP).
- **Último periodo cerrado:** 2026-10.
- **Plazo para reportar la exposición:** 10 días calendario después del cierre del mes. Lo dice la declaración de apetito.
- **Revisión de la declaración por la junta:** cada 12 meses. También lo dice la declaración.
- **Revisión de cada límite:** la tabla de límites ya trae la fecha de la próxima revisión, así que no hubo que proponer cada cuántos meses.
- **Eventos:** 30 días para registrarlos y una ventana de 12 meses para contarlos como repetidos. Lo dice la política de riesgo operacional.
- **Rostrum:** sí se publica. **Estado:** `estado-riesgos/900555476-minera-del-nordeste-antioqueno-sintetica`.
- **Marca de la carpeta:** quedó `_CRITERIO_RIESGOS.txt`.

**Términos (versión 1.6):**
> Criterio entrega a la dirección análisis contrastado contra la evidencia: cada cifra, cada señal y cada vencimiento con la cita del documento del que sale. No sustituye el juicio de quien decide ni la asesoría profesional: la decisión, y su verificación, son de quien la firma. Procesa los documentos que usted le indique y dice lo que muestran; lo que se acordó fuera de ellos no lo conoce. Lo ejecuta un modelo de lenguaje (LLM), que puede equivocarse, y por eso ningún dato llega sin su fuente. Sus documentos se procesan en la infraestructura de la plataforma de IA donde lo ejecuta, no solo en su equipo. Cada versión se prueba antes de publicarse y su evidencia es pública; la garantía y la responsabilidad son las de la licencia Apache 2.0. Se acepta una vez y deja un comprobante en Markdown y PDF con su huella SHA-256; actualizar no pide aceptar de nuevo, salvo que estos términos cambien. Términos completos y nota legal: https://www.josenanez.com/es/agents/criterio-pmo/legal

José Francisco Ñáñez los aceptó el 2026-11-25. El comprobante quedó en `.criterio/terminos/aceptacion-criterio-risk-appetite-1.5.0-2026-11-25.md` y en el `.pdf` del mismo nombre. La configuración quedó en `.criterio/apetito/900555476/config.json`.

**Ficha de 2026-10:**
- La junta revisó la declaración por última vez el 2025-08-28.
- El comité de riesgos aprobó los excesos de L-04, L-06 y L-07 en su sesión del 2026-11-12.
- Para L-03 el acta solo «toma nota del plan de acción», así que no lo registré como aprobación.

El motor abrió además otras señales que este reporte no muestra:
- la declaración de apetito está vencida;
- dos límites no tienen dueño;
- dos límites tienen la revisión vencida;
- dos riesgos no tienen límite.

Esas las muestran `/criterio-risk-appetite:framework-check` y `/criterio-risk-appetite:coverage-check`.

# Cada exposición contra su límite · Minera del Nordeste Antioqueño Sintética · periodo 2026-10

**Entidad:** Minera del Nordeste Antioqueño Sintética (900555476) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Severo, versión 1.5.0 · **Comando:** `limit-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una exposición sigue excedida y el plan de acción del exceso venció sin cerrarse (`breach_plan_overdue`) | L-51 · Cartera vencida de grandes clientes: la exposición de 2026-10 sigue excedida (9.4 frente a un límite máximo de 8) y el plan venció el 2026-10-20 sin cerrarse | 1,40 | Gerencia comercial | 36 | `00-marco/limites.xlsx` fila 10 · `10-exposicion/exposicion_2026-10.xlsx` fila 10 · `10-exposicion/planes_de_accion.xlsx` fila 3 |
| 2 | Una exposición supera su límite y no tiene plan de acción ni aprobación del exceso (`limit_breached_without_plan`) | L-12 · Cuentas por cobrar vencidas de oro en barras: la exposición de 2026-10 es 4.6 % y el límite máximo es 4; no hay plan de acción ni aprobación del exceso | 0,60 | Gerencia comercial | — | `00-marco/limites.xlsx` fila 9 · `10-exposicion/exposicion_2026-10.xlsx` fila 9 |
| 3 | Una exposición supera su límite y no tiene plan de acción ni aprobación del exceso (`limit_breached_without_plan`) | L-01 · Cuentas por cobrar vencidas de compradores de concentrado: la exposición de 2026-10 es 6.4 % y el límite máximo es 6; no hay plan de acción ni aprobación del exceso | 0,40 | Gerencia comercial | — | `00-marco/limites.xlsx` fila 2 · `10-exposicion/exposicion_2026-10.xlsx` fila 2 |
| 4 | Un área reportó su exposición después del plazo que fija el marco (`exposure_report_late`) | L-02 · Cobertura de caja a 90 días: Tesorería reportó su exposición de 2026-10 el 2026-11-18, y el marco da 10 días después del cierre: hasta el 2026-11-10 | — | Tesorería | 8 | `10-exposicion/exposicion_2026-10.xlsx` fila 3 |
| 5 | Un área reportó su exposición después del plazo que fija el marco (`exposure_report_late`) | L-42 · Cupos de contraparte utilizados: Tesorería reportó su exposición de 2026-10 el 2026-11-16, y el marco da 10 días después del cierre: hasta el 2026-11-10 | — | Tesorería | 6 | `10-exposicion/exposicion_2026-10.xlsx` fila 13 |

## El resultado

**Plazo del marco para reportar:** 10 días después del cierre, hasta el 2026-11-10.

| Límite | Métrica | Límite | Exposición | Excedido | Plan o aprobación | Área | Reportó |
|---|---|---|---|---|---|---|---|
| L-01 | Cuentas por cobrar vencidas de compradores de concentrado | máximo 6 % | 6.4 | sí | — | Facturación | 2026-11-06 |
| L-02 | Cobertura de caja a 90 días | mínimo 120 % | 131 | no | — | Tesorería | 2026-11-18 |
| L-03 | Concentración en el mayor comprador de concentrado | máximo 10 % | 11.2 | sí | plan · vence 2027-01-31 · Abierto | Comercialización | 2026-11-05 |
| L-04 | Pérdidas por hurto de mineral sobre ingresos | máximo 0.5 % | 0.62 | sí | aprobado | Operaciones | 2026-11-07 |
| L-05 | Exposición a contrapartes sin garantía | máximo 15 % | 12 | no | — | Tesorería | 2026-11-09 |
| L-06 | Pérdidas operacionales sobre el patrimonio | máximo 1 % | 1.1 | sí | aprobado | Operaciones | 2026-11-08 |
| L-07 | Exposición al mayor contratista de transporte | máximo 20 % | 23 | sí | aprobado | Tesorería | 2026-11-09 |
| L-12 | Cuentas por cobrar vencidas de oro en barras | máximo 4 % | 4.6 | sí | — | Gerencia comercial | 2026-11-06 |
| L-51 | Cartera vencida de grandes clientes | máximo 8 % | 9.4 | sí | plan · vence 2026-10-20 · Abierto | Gerencia comercial | 2026-11-06 |
| L-22 | Concentración de la producción en un tajo | máximo 25 % | 21 | no | — | Gerencia comercial | 2026-11-05 |
| L-32 | Exposición en moneda extranjera | máximo 20 % | 14 | no | — | Tesorería | 2026-11-04 |
| L-42 | Cupos de contraparte utilizados | máximo 80 % | 62 | no | — | Tesorería | 2026-11-16 |

Qué se hace con un exceso lo deciden el comité y la junta: aquí se dice cuál no tiene plan ni aprobación.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-marco/limites.xlsx`
- `10-exposicion/exposicion_2026-10.xlsx`
- `10-exposicion/planes_de_accion.xlsx`
- Fuentes técnicas: F-01, F-10 (families/criterio-cro/FUENTES.es.md)

**Cuándo vuelvo:** sin reloj. No creé la tarea programada porque en esta prueba nadie dio un sí explícito. Se corre a mano con `/criterio-risk-appetite:appetite-wake`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.