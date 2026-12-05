# /criterio-data-quality:regulatory-reports 

Hay dos señales abiertas: una cifra de depósitos reportada que difiere de la contabilidad más que la tolerancia, y un reporte mensual transmitido tarde. El reporte de riesgo de crédito trimestral aún no se transmite.

# Los reportes a los supervisores · Banco Cordillera Sintético · periodo 2026-11

**Entidad:** Banco Cordillera Sintético (901555777) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Ariadna, versión 1.7.0 · **Comando:** `regulatory-reports`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una cifra reportada al supervisor difiere de la contabilidad más que la tolerancia (`regulatory_figure_differs`) | Estados financieros mensuales · Depósitos del público: se reportó 965,000 y la contabilidad dice 980,000 (1.53 %, la tolerancia es 0.5 %) | -15.000,00 | — | — | `40-reportes/cifras.csv` fila 3 |
| 2 | Un reporte al supervisor se transmitió después de su fecha límite, o venció sin transmitir (`regulatory_report_late`) | Estados financieros mensuales (Supervisor financiero): se transmitió el 2026-11-18 y vencía el 2026-11-15 | — | Contraloría | 3 | `40-reportes/calendario.csv` fila 2 |

## El resultado

| Reporte | Supervisor | Vence | Transmitido | Responsable |
|---|---|---|---|---|
| Estados financieros mensuales | Supervisor financiero | 2026-11-15 | 2026-11-18 | Contraloría |
| Encaje y liquidez | Banco central | 2026-11-20 | 2026-11-19 | Tesorería |
| Riesgo de crédito trimestral | Supervisor financiero | 2026-12-28 | — | Riesgos |

**Cifras reportadas cruzadas con la contabilidad:** 3

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `40-reportes/calendario.csv`
- `40-reportes/cifras.csv`

La corrida quedó registrada como `2026-11-25-regulatory-reports-1`. El texto de arriba está guardado en `estado-datos/901555777-banco-cordillera-sintetico/corridas/salida-regulatory-reports.md`.

Los términos (versión 1.6) ya estaban vigentes, así que no se pidió aceptación. No hizo falta registrar a José Francisco Ñáñez.