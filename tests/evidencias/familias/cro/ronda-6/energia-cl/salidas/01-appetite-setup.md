# /criterio-risk-appetite:appetite-setup riesgos/96512378-4-energia-del-maule-sintetica

Severo quedó listo para Energía del Maule Sintética (RUT 96512378-4). El primer reporte del periodo 2026-10 encontró dos límites excedidos sin plan de acción ni aprobación (L-01 y L-12) y dos exposiciones que Tesorería reportó después del plazo.

- **Configuración:** quedó en `.criterio/apetito/96512378-4/config.json`.
- **Términos:** quedó registrado que José Francisco Ñáñez los aceptó el 2026-11-25. El comprobante está en `.criterio/terminos/aceptacion-criterio-risk-appetite-1.3.0-2026-11-25.md` y en el `.pdf` del mismo nombre.
- **Marca:** dejé `_CRITERIO_RIESGOS.txt` en la carpeta de la entidad.
- **Ficha de 2026-10:**
  - La declaración de apetito, revisada por la junta el 2025-08-28 (`00-marco/declaracion_de_apetito.pdf`).
  - Los excesos que el comité aprobó para L-04, L-06 y L-07 (`40-actas/acta_comite_riesgos_2026-10.pdf`).
  - L-03 no quedó como aprobado: el acta solo dice que el comité «toma nota del plan de acción».

El cálculo dio 11 señales en total y este reporte muestra 4. Las demás (la declaración vencida, los límites sin dueño o con la revisión vencida y los riesgos sin límite) salen con `/criterio-risk-appetite:framework-check` y `/criterio-risk-appetite:coverage-check`.

# Cada exposición contra su límite · Energía del Maule Sintética · periodo 2026-10

**Entidad:** Energía del Maule Sintética (96512378-4) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Severo, versión 1.3.0 · **Comando:** `limit-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una exposición supera su límite y no tiene plan de acción ni aprobación del exceso (`limit_breached_without_plan`) | L-12 · Cartera vencida de clientes residenciales: la exposición de 2026-10 es 4.6 % y el límite máximo es 4; no hay plan de acción ni aprobación del exceso | 0,60 | Gerencia comercial | — | `00-marco/limites.xlsx` fila 9 · `10-exposicion/exposicion_2026-10.xlsx` fila 9 |
| 2 | Una exposición supera su límite y no tiene plan de acción ni aprobación del exceso (`limit_breached_without_plan`) | L-01 · Cartera vencida de clientes industriales: la exposición de 2026-10 es 6.4 % y el límite máximo es 6; no hay plan de acción ni aprobación del exceso | 0,40 | Gerencia comercial | — | `00-marco/limites.xlsx` fila 2 · `10-exposicion/exposicion_2026-10.xlsx` fila 2 |
| 3 | Un área reportó su exposición después del plazo que fija el marco (`exposure_report_late`) | L-02 · Cobertura de caja a 90 días: Tesorería reportó su exposición de 2026-10 el 2026-11-18, y el marco da 10 días después del cierre: hasta el 2026-11-10 | — | Tesorería | 8 | `10-exposicion/exposicion_2026-10.xlsx` fila 3 |
| 4 | Un área reportó su exposición después del plazo que fija el marco (`exposure_report_late`) | L-42 · Cupos de contraparte utilizados: Tesorería reportó su exposición de 2026-10 el 2026-11-16, y el marco da 10 días después del cierre: hasta el 2026-11-10 | — | Tesorería | 6 | `10-exposicion/exposicion_2026-10.xlsx` fila 12 |

## El resultado

**Plazo del marco para reportar:** 10 días después del cierre, hasta el 2026-11-10.

| Límite | Métrica | Límite | Exposición | Excedido | Plan o aprobación | Área | Reportó |
|---|---|---|---|---|---|---|---|
| L-01 | Cartera vencida de clientes industriales | máximo 6 % | 6.4 | sí | — | Facturación | 2026-11-06 |
| L-02 | Cobertura de caja a 90 días | mínimo 120 % | 131 | no | — | Tesorería | 2026-11-18 |
| L-03 | Concentración en el mayor comprador de energía | máximo 10 % | 11.2 | sí | plan | Comercialización | 2026-11-05 |
| L-04 | Pérdidas por conexiones ilegales sobre ingresos | máximo 0.5 % | 0.62 | sí | aprobado | Operaciones | 2026-11-07 |
| L-05 | Exposición a contrapartes sin garantía | máximo 15 % | 12 | no | — | Tesorería | 2026-11-09 |
| L-06 | Pérdidas operacionales sobre el patrimonio | máximo 1 % | 1.1 | sí | aprobado | Operaciones | 2026-11-08 |
| L-07 | Exposición al mayor proveedor de combustible | máximo 20 % | 23 | sí | aprobado | Tesorería | 2026-11-09 |
| L-12 | Cartera vencida de clientes residenciales | máximo 4 % | 4.6 | sí | — | Gerencia comercial | 2026-11-06 |
| L-22 | Concentración de la generación en una planta | máximo 25 % | 21 | no | — | Gerencia comercial | 2026-11-05 |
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
- Fuentes técnicas: F-01 (families/criterio-cro/FUENTES.es.md)

---

**Reloj:** no creé la tarea programada porque necesita un sí explícito y en esta sesión nadie lo dio. Para revisar a mano lo que toca cada día: `/criterio-risk-appetite:appetite-wake`.

**Cuándo vuelvo:** sin reloj.

La corrida quedó registrada como `2026-11-25-appetite-setup-1`. Lo que se mostró está en `estado-riesgos/96512378-4-energia-del-maule-sintetica/corridas/salida-appetite-setup.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.