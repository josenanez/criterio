# /criterio-campaigns:invoice-check 

Los términos (versión 1.6) estaban vigentes y ya aceptados. Dos de las nueve facturas de pauta de noviembre no tienen campaña ni orden de compra.

# Cada factura con su campaña · Lojas Paulistas Sintéticas · periodo 2026-11

**Entidad:** Lojas Paulistas Sintéticas (33123456000190) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Próspero, versión 1.2.0 · **Comando:** `invoice-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una factura de pauta no tiene campaña del plan ni orden de compra (`media_invoice_unmatched`) | F-105 · Rádio Sintética: no dice a qué campaña pertenece y no tiene orden de compra | 70.000,00 | — | — | `50-campanas/notas_fiscais_de_midia.xlsx` fila 6 |
| 2 | Una factura de pauta no tiene campaña del plan ni orden de compra (`media_invoice_unmatched`) | F-22 · Imprensa Sintética: no dice a qué campaña pertenece y no tiene orden de compra | 40.000,00 | — | — | `50-campanas/notas_fiscais_de_midia.xlsx` fila 10 |

## El resultado

| Factura | Proveedor | Campaña | Orden de compra | Valor | En el plan |
|---|---|---|---|---|---|
| F-101 | Emissora Sintética | C-01 | OC-301 | 600,000 | sí |
| F-102 | Emissora Sintética | C-01 | OC-301 | 480,000 | sí |
| F-103 | Redes Sintéticas | C-02 | OC-302 | 180,000 | sí |
| F-104 | Mídia Exterior Sintética | C-03 | OC-303 | 250,000 | sí |
| F-105 | Rádio Sintética | — | — | 70,000 | no |
| F-321 | Digital Sintética | C-32 | OC-32 | 120,000 | sí |
| F-322 | Digital Sintética | C-32 | OC-32 | 110,000 | sí |
| F-42 | Mídia Exterior Sintética | C-42 | OC-42 | 90,000 | sí |
| F-22 | Imprensa Sintética | — | — | 40,000 | no |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `50-campanas/notas_fiscais_de_midia.xlsx`
- Fuentes técnicas: F-02 (families/criterio-cmo/FUENTES.es.md)

---
La corrida quedó registrada como `2026-11-25-invoice-check-1`. El reporte está en `estado-mercadeo/33123456000190-lojas-paulistas-sinteticas/campanas/2026-11/reporte-invoice-check.md`, y lo mostrado, en `corridas/salida-invoice-check.md` de esa misma carpeta. Qué se hace con F-105 y F-22 lo deciden mercadeo y finanzas.