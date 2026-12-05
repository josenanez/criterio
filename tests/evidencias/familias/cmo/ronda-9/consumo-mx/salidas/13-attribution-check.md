# /criterio-campaigns:attribution-check 

Periodo 2026-10, el único con documentos en la carpeta. Los términos ya estaban vigentes y aceptados, así que no hizo falta registrarlos de nuevo.
Hay una conversión contada por dos campañas y otra sin campaña del plan; la decisión sobre ambas es del área de mercadeo.

# La atribución · Consumo Maya Sintético · periodo 2026-10

**Entidad:** Consumo Maya Sintético (cms210415xy3) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Próspero, versión 1.7.0 · **Comando:** `attribution-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una conversión la cuentan como suya dos o más campañas (`conversion_double_attributed`) | V-004: la cuentan como suya 2 campañas (C-01, C-02) | — | — | — | `50-campanas/conversiones.xlsx` fila 5 · `50-campanas/conversiones.xlsx` fila 11 |
| 2 | Una conversión no tiene una campaña del plan (`conversion_without_campaign`) | V-009: no tiene una campaña del plan a la cual atribuirse | — | — | — | `50-campanas/conversiones.xlsx` fila 12 |

## El resultado

**Regla de atribución:** última interacción. Cada conversión cuenta una sola vez.

| Campaña | Conversiones atribuidas |
|---|---|
| C-01 | 5 |
| C-02 | 3 |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `50-campanas/conversiones.xlsx`
- Fuentes técnicas: F-02 (families/criterio-cmo/FUENTES.es.md)

La corrida quedó registrada como `2026-11-25-attribution-check-1`. La salida completa está en `estado-mercadeo/cms210415xy3-consumo-maya-sintetico/corridas/salida-attribution-check.md`.