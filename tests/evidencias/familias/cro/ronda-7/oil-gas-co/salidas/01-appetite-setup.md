# /criterio-risk-appetite:appetite-setup riesgos/900555934-petrolera-de-los-llanos-orientales-sintetica

Severo quedó configurado para Petrolera de los Llanos Orientales Sintética (NIT 900555934), y ya corrió el primer reporte de límites. Como nadie respondía, tomé cada respuesta de los documentos.

**Configuración**
- **Carpeta:** `riesgos/900555934-petrolera-de-los-llanos-orientales-sintetica`. Era la única candidata. Tiene 00-marco/, 10-exposicion/, 20-indicadores/, 30-eventos/ y 40-actas/.
- **País y moneda:** Colombia, COP.
- **Último periodo cerrado:** 2026-10.
- **Plazos:**
  - Las áreas tienen 10 días después del cierre para reportar su exposición (declaración, p. 1).
  - La junta revisa la declaración cada 12 meses (declaración, p. 1).
  - La tabla de límites trae la fecha de la próxima revisión de cada límite, así que no hizo falta fijar cada cuánto se revisa un límite.
- **Publicar en Rostrum:** sí.
- **Dónde guardo lo que encuentro:** `estado-riesgos/900555934-petrolera-de-los-llanos-orientales-sintetica`.
- **Archivo de configuración:** `.criterio/apetito/900555934/config.json`.
- **Términos v1.6:** los aceptó José Francisco Ñáñez el 2026-11-25. El comprobante quedó en `.criterio/terminos/aceptacion-criterio-risk-appetite-1.5.0-2026-11-25.md` y `.pdf`.
- **Marca:** dejé `_CRITERIO_RIESGOS.txt` en la carpeta.

**Ficha de 2026-10**
- La junta revisó la declaración por última vez el 2025-08-28.
- El comité aprobó los excesos de L-04, L-06 y L-07 (acta de octubre de 2026).
- Sobre L-03 el acta solo dice que el comité «toma nota» del plan. Eso no es una aprobación, así que no la registré como tal.

---

# Cada exposición contra su límite · Petrolera de los Llanos Orientales Sintética · periodo 2026-10

**Entidad:** Petrolera de los Llanos Orientales Sintética (900555934) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Severo, versión 1.5.0 · **Comando:** `limit-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una exposición sigue excedida y el plan de acción del exceso venció sin cerrarse (`breach_plan_overdue`) | L-51 · Cartera vencida de grandes clientes: la exposición de 2026-10 sigue excedida (9.4 frente a un límite máximo de 8) y el plan venció el 2026-10-20 sin cerrarse | 1,40 | Gerencia comercial | 36 | `00-marco/limites.xlsx` fila 10 · `10-exposicion/exposicion_2026-10.xlsx` fila 10 · `10-exposicion/planes_de_accion.xlsx` fila 3 |
| 2 | Una exposición supera su límite y no tiene plan de acción ni aprobación del exceso (`limit_breached_without_plan`) | L-12 · Cuentas por cobrar vencidas de gas natural: la exposición de 2026-10 es 4.6 % y el límite máximo es 4; no hay plan de acción ni aprobación del exceso | 0,60 | Gerencia comercial | — | `00-marco/limites.xlsx` fila 9 · `10-exposicion/exposicion_2026-10.xlsx` fila 9 |
| 3 | Una exposición supera su límite y no tiene plan de acción ni aprobación del exceso (`limit_breached_without_plan`) | L-01 · Cuentas por cobrar vencidas de compradores de crudo: la exposición de 2026-10 es 6.4 % y el límite máximo es 6; no hay plan de acción ni aprobación del exceso | 0,40 | Gerencia comercial | — | `00-marco/limites.xlsx` fila 2 · `10-exposicion/exposicion_2026-10.xlsx` fila 2 |
| 4 | Un área reportó su exposición después del plazo que fija el marco (`exposure_report_late`) | L-02 · Cobertura de caja a 90 días: Tesorería reportó su exposición de 2026-10 el 2026-11-18, y el marco da 10 días después del cierre: hasta el 2026-11-10 | — | Tesorería | 8 | `10-exposicion/exposicion_2026-10.xlsx` fila 3 |
| 5 | Un área reportó su exposición después del plazo que fija el marco (`exposure_report_late`) | L-42 · Cupos de contraparte utilizados: Tesorería reportó su exposición de 2026-10 el 2026-11-16, y el marco da 10 días después del cierre: hasta el 2026-11-10 | — | Tesorería | 6 | `10-exposicion/exposicion_2026-10.xlsx` fila 13 |

## El resultado

**Plazo del marco para reportar:** 10 días después del cierre, hasta el 2026-11-10.

| Límite | Métrica | Límite | Exposición | Excedido | Plan o aprobación | Área | Reportó |
|---|---|---|---|---|---|---|---|
| L-01 | Cuentas por cobrar vencidas de compradores de crudo | máximo 6 % | 6.4 | sí | — | Facturación | 2026-11-06 |
| L-02 | Cobertura de caja a 90 días | mínimo 120 % | 131 | no | — | Tesorería | 2026-11-18 |
| L-03 | Concentración en el mayor comprador de crudo | máximo 10 % | 11.2 | sí | plan · vence 2027-01-31 · Abierto | Comercialización | 2026-11-05 |
| L-04 | Pérdidas por hurto de crudo sobre ingresos | máximo 0.5 % | 0.62 | sí | aprobado | Operaciones | 2026-11-07 |
| L-05 | Exposición a contrapartes sin garantía | máximo 15 % | 12 | no | — | Tesorería | 2026-11-09 |
| L-06 | Pérdidas operacionales sobre el patrimonio | máximo 1 % | 1.1 | sí | aprobado | Operaciones | 2026-11-08 |
| L-07 | Exposición al mayor contratista de perforación | máximo 20 % | 23 | sí | aprobado | Tesorería | 2026-11-09 |
| L-12 | Cuentas por cobrar vencidas de gas natural | máximo 4 % | 4.6 | sí | — | Gerencia comercial | 2026-11-06 |
| L-51 | Cartera vencida de grandes clientes | máximo 8 % | 9.4 | sí | plan · vence 2026-10-20 · Abierto | Gerencia comercial | 2026-11-06 |
| L-22 | Concentración de la producción en un campo | máximo 25 % | 21 | no | — | Gerencia comercial | 2026-11-05 |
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

---

**Cuándo vuelvo:** sin reloj. La tarea programada necesita un sí explícito y en esta prueba nadie lo dio. A mano se corre con `/criterio-risk-appetite:appetite-wake`.

Este reporte es solo el de límites. El motor encontró otras 7 señales en el periodo, 12 en total: la declaración pasó su plazo de revisión, 2 riesgos sin límite, 2 límites sin dueño y 2 límites con la revisión vencida. Esas las muestran `/criterio-risk-appetite:framework-check` y `/criterio-risk-appetite:coverage-check`.

La corrida quedó registrada como `2026-11-25-appetite-setup-1`, y lo mostrado quedó en `estado-riesgos/900555934-petrolera-de-los-llanos-orientales-sintetica/corridas/salida-appetite-setup.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.