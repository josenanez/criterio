# /criterio-sales:forecast-check 

Se comprometieron 2.775.000,00 en el acta del comité y lo cerrado suma 1.850.000,00. No hay oportunidades abiertas ponderadas. La diferencia es 925.000,00, por encima de la tolerancia.

# El pronóstico contra su respaldo · Soluções Digitais do Tietê · periodo 2026-10

**Entidad:** Soluções Digitais do Tietê (45678901000175) · **Fecha de corte:** 2026-11-03 · **Procesado:** 2026-11-05 · **Agente:** Augusto, versión 1.5.0 · **Comando:** `forecast-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Lo comprometido supera lo que suman las oportunidades con evidencia, ponderadas por su etapa, más de la tolerancia configurada (`forecast_unsupported`) | 2026-10: se comprometieron 2.775.000,00 y lo cerrado más lo ponderado con evidencia suma 1.850.000,00; la tolerancia es 10 % | 925.000,00 | — | — | `20-comite/ata-comite-comercial-2026-10-02.docx, «Previsão de outubro»` · `10-crm/oportunidades-2026-11-03.csv` |

## El resultado

**Comprometido:** 2.775.000,00 · **Cerrado:** 1.850.000,00 · **Ponderado con evidencia:** 0,00 · **Ponderado sin evidencia:** 0,00 · **Respaldo:** 1.850.000,00 · **Diferencia:** 925.000,00

La tabla de oportunidades salió vacía. El pronóstico que se compromete es de una persona; aquí solo se dice qué lo sostiene.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Las ocho preguntas del reporte se respondieron con la respuesta sugerida. La última fue la aceptación de los términos 1.6, registrada a nombre de José Francisco Ñáñez.

## Fuentes

- `10-crm/oportunidades-2026-11-03.csv`
- `20-comite/ata-comite-comercial-2026-10-02.docx, «Previsão de outubro»`

La corrida quedó registrada como `2026-11-05-forecast-check-1`. La salida está en `estado-comercial/45678901000175-solucoes-digitais-do-tiete/corridas/salida-forecast-check.md`.

Dos cosas no coinciden con lo que pedía el comando:
- **Resumen de preguntas:** arriba condensé las preguntas del reporte. La lista completa está en el archivo guardado.
- **Ruta del reporte del motor:** no verifiqué que esté en `<estado>/comercial/2026-10/reporte-forecast-check.md`. El motor imprimió el reporte y no dijo dónde lo guardó.