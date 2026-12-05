# /criterio-audit-plan:universe-check 

Los términos (versión 1.6) ya estaban vigentes para esta instalación, así que no hizo falta registrar una aceptación nueva.

# El universo auditable · Banco Andino Sintético · periodo 2026-11

**Entidad:** Banco Andino Sintético (901777321) · **Fecha de corte:** 2026-11-24 · **Procesado:** 2026-11-24 · **Agente:** Prudencia, versión 1.7.0 · **Comando:** `universe-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un riesgo de la matriz está en una unidad que el universo auditable no tiene (`risk_unit_not_in_universe`) | R-07 · Interrupción de la continuidad del negocio: la matriz lo asigna a la unidad «U-11», que no está en el universo auditable | — | — | — | `10-plan/matriz_de_riesgos.xlsx` fila 8 |

## El resultado

**Unidades en el universo auditable:** 7 · **Riesgos en la matriz:** 7

| Riesgo | Descripción | Unidad que no está en el universo |
|---|---|---|
| R-07 | Interrupción de la continuidad del negocio | U-11 |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `10-plan/matriz_de_riesgos.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cae/FUENTES.es.md)

La corrida quedó registrada como `2026-11-24-universe-check-1`. La salida está en `estado-auditoria/901777321-banco-andino-sintetico/corridas/salida-universe-check.md`.