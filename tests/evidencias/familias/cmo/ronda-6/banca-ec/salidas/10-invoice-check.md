# /criterio-campaigns:invoice-check 

Dos facturas de pauta no traen campaña del plan ni orden de compra; el resto está enlazado. La decisión sobre qué se paga es del área de mercadeo con finanzas.

# Cada factura con su campaña · Banco de la Sierra Sintético · periodo 2026-11

**Entidad:** Banco de la Sierra Sintético (1790246813001) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Próspero, versión 1.3.0 · **Comando:** `invoice-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una factura de pauta no tiene campaña del plan ni orden de compra (`media_invoice_unmatched`) | F-105 · Radio Sintética: no dice a qué campaña pertenece y no tiene orden de compra | 1,750.00 | — | — | `50-campanas/facturas_de_pauta.xlsx` fila 6 |
| 2 | Una factura de pauta no tiene campaña del plan ni orden de compra (`media_invoice_unmatched`) | F-22 · Prensa Sintética: no dice a qué campaña pertenece y no tiene orden de compra | 1,000.00 | — | — | `50-campanas/facturas_de_pauta.xlsx` fila 10 |

## El resultado

| Factura | Proveedor | Campaña | Orden de compra | Valor | En el plan |
|---|---|---|---|---|---|
| F-101 | Televisora Sintética | C-01 | OC-301 | 15,000 | sí |
| F-102 | Televisora Sintética | C-01 | OC-301 | 12,000 | sí |
| F-103 | Redes Sintéticas | C-02 | OC-302 | 4,500 | sí |
| F-104 | Exteriores Sintéticos | C-03 | OC-303 | 6,250 | sí |
| F-105 | Radio Sintética | — | — | 1,750 | no |
| F-321 | Digital Sintética | C-32 | OC-32 | 3,000 | sí |
| F-322 | Digital Sintética | C-32 | OC-32 | 2,750 | sí |
| F-42 | Exteriores Sintéticos | C-42 | OC-42 | 2,250 | sí |
| F-22 | Prensa Sintética | — | — | 1,000 | no |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `50-campanas/facturas_de_pauta.xlsx`
- Fuentes técnicas: F-02 (families/criterio-cmo/FUENTES.es.md)

Corrida registrada como `2026-11-25-invoice-check-1`. Los términos ya estaban vigentes, así que no hizo falta registrar una aceptación nueva.