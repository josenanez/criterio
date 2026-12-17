# /criterio-legal:contract-execution 

Los términos ya estaban vigentes (versión 1.6), así que no registré ninguna aceptación. Corrí el reporte con fecha de corte 2026-10-06 y encontré dos señales.

# Pagos y garantías · Operador de Telecomunicaciones del Altiplano Sintético · al 2026-10-06

**Entidad:** Operador de Telecomunicaciones del Altiplano Sintético (6638401K) · **Fecha de corte:** 2026-10-06 · **Procesado:** 2026-10-06 · **Agente:** Fidel, versión 2.2.3 · **Comando:** `contract-execution`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Lo pagado supera el valor del contrato más sus otrosíes (`payments_over_value`) | CTR-5202: pagado 4,897,200.00 contra un valor de 4,620,000.00 con sus otrosíes | 277,200.00 | — | — | `10-registro/pagos-2026-09-30.csv` fila 6 · `10-registro/pagos-2026-09-30.csv` fila 7 · `contratos/CTR-5202-interconexion-regional-centroamericana-s/10-contrato/contrato.md` |
| 2 | El contrato exige una garantía y no hay póliza aportada (`guarantee_missing`) | CTR-5203: exige la garantía de calidad y no hay póliza aportada en 20-garantias/ | — | — | — | `contratos/CTR-5203-arrendadora-de-locales-del-altiplano-sin/10-contrato/contrato.md, cláusula 9` |

## El resultado

| Contrato | Valor con otrosíes | Pagado | Saldo | Último pago |
|---|---|---|---|---|
| CTR-5201 | 3,360,000.00 | 1,008,000.00 | 2,352,000.00 | 2026-09-10 |
| CTR-5202 | 4,620,000.00 | 4,897,200.00 | -277,200.00 | 2026-09-10 |
| CTR-5203 | 2,520,000.00 | 756,000.00 | 1,764,000.00 | 2026-09-10 |
| CTR-5204 | 1,260,000.00 | 378,000.00 | 882,000.00 | 2026-09-10 |
| CTR-5205 | 840,000.00 | 252,000.00 | 588,000.00 | 2026-09-10 |
| CTR-5206 | 2,100,000.00 | 630,000.00 | 1,470,000.00 | 2026-07-10 |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `10-registro/pagos-2026-09-30.csv`
- `contratos/CTR-5202-interconexion-regional-centroamericana-s/10-contrato/contrato.md`
- `contratos/CTR-5203-arrendadora-de-locales-del-altiplano-sin/10-contrato/contrato.md, cláusula 9`

La corrida quedó registrada como `2026-10-06-contract-execution-1`. El texto mostrado está en `estado-legal/6638401K-operador-de-telecomunicaciones-del-altip/corridas/salida-contract-execution.md`.