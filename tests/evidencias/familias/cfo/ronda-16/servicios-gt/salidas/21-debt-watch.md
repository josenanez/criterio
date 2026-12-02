# /criterio-treasury:debt-watch 

Aviso: la obligación que vence primero es el crédito de tesorería, a 20 días, y los dos covenants cumplen.

# La deuda y sus covenants · Consultores del Pacífico Guatemalteco (sintéticos) · periodo 2026-09

**Entidad:** Consultores del Pacífico Guatemalteco (sintéticos) (71452362) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Áurea, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `debt-watch`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una obligación de deuda o una inversión vence dentro de los días configurados (`maturity_near`) | Crédito de tesorería (deuda, Banco del Norte) vence el 2026-10-26, en 20 días | 3,600,000.00 | — | 20 | `00-referencia/registro-deuda.csv` fila 2 |

## El resultado

| Obligación | Indicador | Valor | Límite | Estado |
|---|---|---|---|---|
| Crédito de tesorería | Razón corriente | 3.08 | >= 1.54 | cumple |
| Crédito de tesorería | Endeudamiento | 0.32 | <= 0.65 | cumple |

| Obligación | Tipo | Contraparte | Saldo | Vence | Días |
|---|---|---|---|---|---|
| Crédito de tesorería | deuda | Banco del Norte | 3,600,000.00 | 2026-10-26 | 20 |
| Inversión a término | inversion | Banco del Sur | 1,350,000.00 | 2027-04-24 | 200 |

Áurea no recomienda una inversión, un financiamiento ni una cobertura: la decisión es de una persona.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-referencia/registro-deuda.csv`

---
Los términos ya estaban vigentes (versión 1.6, aceptada el 2026-10-06 por José Francisco Ñáñez), así que no hubo que registrarlos de nuevo. La corrida quedó registrada como `2026-10-06-debt-watch-1`.