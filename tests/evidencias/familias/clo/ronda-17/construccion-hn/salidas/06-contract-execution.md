# /criterio-legal:contract-execution 

Los términos (v1.6) ya estaban aceptados por José Francisco Ñáñez el 2026-10-06, así que no hizo falta registrarlos otra vez. Corrí el reporte con corte al 2026-10-06. El motor registró la corrida con 5 hallazgos, pero el reporte muestra solo 2 señales. No sé por qué difieren.

# Pagos y garantías · Constructora del Valle de Sula Sintética · al 2026-10-06

**Entidad:** Constructora del Valle de Sula Sintética (08010005824631) · **Fecha de corte:** 2026-10-06 · **Procesado:** 2026-10-06 · **Agente:** Fidel, versión 1.9.1 · **Comando:** `contract-execution`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Lo pagado supera el valor del contrato más sus otrosíes (`payments_over_value`) | CTR-5002: pagado 6,890,000.01 contra un valor de 6,500,000.00 con sus otrosíes | 390,000.01 | — | — | `10-registro/pagos-2026-09-30.csv` fila 6 · `10-registro/pagos-2026-09-30.csv` fila 7 · `contratos/CTR-5002-cementos-y-aceros-del-norte-sintetica-s/10-contrato/contrato.md` |
| 2 | La póliza aportada vence antes de lo que exige el contrato (`guarantee_expires_early`) | CTR-5001: la póliza de cumplimiento vence el 2026-12-31 y el contrato la exige hasta el 2027-02-28 | — | — | 59 | `contratos/CTR-5001-software-de-obras-de-sula-sintetica-s-de/20-garantias/poliza-cumplimiento.md` |

## El resultado

| Contrato | Valor con otrosíes | Pagado | Saldo | Último pago |
|---|---|---|---|---|
| CTR-5001 | 10,400,000.00 | 3,120,000.00 | 7,280,000.00 | 2026-09-10 |
| CTR-5002 | 6,500,000.00 | 6,890,000.01 | -390,000.01 | 2026-09-10 |
| CTR-5003 | 7,800,000.00 | 2,340,000.00 | 5,460,000.00 | 2026-09-10 |
| CTR-5004 | 3,900,000.00 | 1,170,000.00 | 2,730,000.00 | 2026-09-10 |
| CTR-5005 | 2,600,000.00 | 780,000.00 | 1,820,000.00 | 2026-09-10 |
| CTR-5006 | 6,500,000.00 | 1,950,000.00 | 4,550,000.00 | 2026-07-10 |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `10-registro/pagos-2026-09-30.csv`
- `contratos/CTR-5001-software-de-obras-de-sula-sintetica-s-de/20-garantias/poliza-cumplimiento.md`
- `contratos/CTR-5002-cementos-y-aceros-del-norte-sintetica-s/10-contrato/contrato.md`

La salida quedó en `estado-legal/08010005824631-constructora-del-valle-de-sula-sintetica/corridas/salida-contract-execution.md`. La corrida quedó registrada como `2026-10-06-contract-execution-1`.