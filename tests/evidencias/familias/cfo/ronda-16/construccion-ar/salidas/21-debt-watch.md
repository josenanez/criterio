# /criterio-treasury:debt-watch 

Corrida de prueba al 2026-10-06 sobre el periodo 2026-09: un covenant en riesgo y el resto cumple. Los términos ya estaban aceptados por José Francisco Ñáñez, versión 1.6, el 2026-10-06, así que no hizo falta registrarlos otra vez.

# La deuda y sus covenants · Constructora del Paraná (sintética) · periodo 2026-09

**Entidad:** Constructora del Paraná (sintética) (30715660438) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Áurea, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `debt-watch`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un indicador de un contrato de deuda, calculado desde el balance que cierra Clara, cruza su límite o queda a menos del margen de él (`covenant_at_risk`) | Crédito de tesorería · Razón corriente: 2.92 contra el límite >= 2.77 (en riesgo), desde el balance de 2026-09 | — | — | — | `00-referencia/covenants.xlsx` fila 2 |

## El resultado

| Obligación | Indicador | Valor | Límite | Estado |
|---|---|---|---|---|
| Crédito de tesorería | Razón corriente | 2.92 | >= 2.77 | en riesgo |
| Crédito de tesorería | Endeudamiento | 0.34 | <= 0.68 | cumple |

| Obligación | Tipo | Contraparte | Saldo | Vence | Días |
|---|---|---|---|---|---|
| Crédito de tesorería | deuda | Banco del Norte | 1.000.000.000,00 | 2027-01-04 | 90 |
| Inversión a término | inversion | Banco del Sur | 375.000.000,00 | 2027-04-24 | 200 |

Áurea no recomienda una inversión, un financiamiento ni una cobertura: la decisión es de una persona.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-referencia/covenants.xlsx`

La corrida quedó registrada como `2026-10-06-debt-watch-1`, con la salida guardada en `estado-finanzas/30715660438-constructora-del-parana-sintetica/corridas/salida-debt-watch.md`.