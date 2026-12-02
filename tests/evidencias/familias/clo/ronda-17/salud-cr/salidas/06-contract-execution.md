# /criterio-legal:contract-execution 

Los términos (versión 1.6) ya estaban vigentes y aceptados, así que no hizo falta registrar una aceptación nueva. El reporte sale con fecha de corte 2026-10-06 y marca dos señales.

# Pagos y garantías · Hospital Metropolitano de la Meseta Sintético · al 2026-10-06

**Entidad:** Hospital Metropolitano de la Meseta Sintético (3101845126) · **Fecha de corte:** 2026-10-06 · **Procesado:** 2026-10-06 · **Agente:** Fidel, versión 1.9.1 · **Comando:** `contract-execution`

## Lo que hay que atender

| # | Señal | Qué | Monto | Cita |
|---|---|---|---|---|
| 1 | Lo pagado supera el valor del contrato más sus otrosíes (`payments_over_value`) | CTR-4902: pagado 303.159.999,99 contra un valor de 286.000.000,00 con sus otrosíes | 17.159.999,99 | `10-registro/pagos-2026-09-30.csv` filas 6 y 7; `contratos/CTR-4902-…/10-contrato/contrato.md` |
| 2 | El contrato exige una garantía y no hay póliza aportada (`guarantee_missing`) | CTR-4903: exige la garantía de calidad y no hay póliza en `20-garantias/` | — | `contratos/CTR-4903-…/10-contrato/contrato.md`, cláusula 9 |

## El resultado

| Contrato | Valor con otrosíes | Pagado | Saldo | Último pago |
|---|---|---|---|---|
| CTR-4901 | 208.000.000,00 | 62.400.000,00 | 145.600.000,00 | 2026-09-10 |
| CTR-4902 | 286.000.000,00 | 303.159.999,99 | -17.159.999,99 | 2026-09-10 |
| CTR-4903 | 156.000.000,00 | 46.800.000,00 | 109.200.000,00 | 2026-09-10 |
| CTR-4904 | 78.000.000,00 | 23.400.000,00 | 54.600.000,00 | 2026-09-10 |
| CTR-4905 | 52.000.000,00 | 15.600.000,00 | 36.400.000,00 | 2026-09-10 |
| CTR-4906 | 130.000.000,00 | 39.000.000,00 | 91.000.000,00 | 2026-07-10 |

**Lo que no se pudo procesar:** nada, todo lo que llegó se procesó.
**Las preguntas que hizo:** ninguna en esta corrida.

Fuentes: `10-registro/pagos-2026-09-30.csv` y los contratos CTR-4902 y CTR-4903.

Dejé lo mostrado en `estado-legal/3101845126-hospital-metropolitano-de-la-meseta-sint/corridas/salida-contract-execution.md`. La corrida quedó registrada como `2026-10-06-contract-execution-1`, con caso «todos».