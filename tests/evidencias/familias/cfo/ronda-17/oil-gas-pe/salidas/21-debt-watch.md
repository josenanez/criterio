# /criterio-treasury:debt-watch 

Un vencimiento cercano, ningún covenant en riesgo. Corte 2026-09-30, corrida del 2026-10-06.

# La deuda y sus covenants · Gas Natural del Cusco (sintética) · periodo 2026-09

**Entidad:** Gas Natural del Cusco (sintética) (20770000018) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Áurea, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `debt-watch`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una obligación de deuda o una inversión vence dentro de los días configurados (`maturity_near`) | Crédito de tesorería (deuda, Banco del Norte) vence el 2026-10-26, en 20 días | 2,000,000.00 | — | 20 | `00-referencia/registro-deuda.xlsx` fila 2 |

## El resultado

| Obligación | Indicador | Valor | Límite | Estado |
|---|---|---|---|---|
| Crédito de tesorería | Razón corriente | 2.99 | >= 1.5 | cumple |
| Crédito de tesorería | Endeudamiento | 0.33 | <= 0.67 | cumple |

| Obligación | Tipo | Contraparte | Saldo | Vence | Días |
|---|---|---|---|---|---|
| Crédito de tesorería | deuda | Banco del Norte | 2,000,000.00 | 2026-10-26 | 20 |
| Inversión a término | inversion | Banco del Sur | 750,000.00 | 2027-04-24 | 200 |

Áurea no recomienda una inversión, un financiamiento ni una cobertura: la decisión es de una persona.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-referencia/registro-deuda.xlsx`

---
Los términos ya estaban aceptados a nombre de José Francisco Ñáñez (2026-10-06, versión 1.6), así que no hizo falta registrarlos de nuevo. Usé el período 2026-09 de la configuración. La corrida quedó registrada como `2026-10-06-debt-watch-1`, con la salida en `estado-finanzas/20770000018/corridas/salida-debt-watch.md`.