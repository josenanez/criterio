# /criterio-legal:obligations-calendar 

Los términos (versión 1.6) ya estaban vigentes y aceptados, así que no hizo falta registrar una aceptación nueva. Hay dos cosas que atender en el reporte.

# Vencimientos, preavisos y obligaciones · Constructora del Valle de Sula Sintética · al 2026-10-06

**Agente:** Fidel, versión 1.9.1

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Pasó la fecha límite del preaviso de un contrato con renovación automática sin una decisión registrada (`renewal_notice_missed`) | CTR-5001: el preaviso venció el 2026-10-01 sin decisión; el contrato se prorroga en sus términos el 2026-10-31 | — | — | 5 | `contratos/CTR-5001-software-de-obras-de-sula-sintetica-s-de/10-contrato/contrato.md` |
| 2 | Una obligación del contrato pasó su fecha sin evidencia (`contract_obligation_overdue`) | CTR-5004 · OBL-1 · Informe mensual de ejecución (agosto): venció el 2026-09-05 y no hay evidencia en 40-ejecucion/ | — | Licencias de Diseño Estructural Sintética, S. A. | 31 | `contratos/CTR-5004-licencias-de-diseno-estructural-sintetic/10-contrato/contrato.md, cláusula 5` |

## El resultado

| Fecha | Contrato | Qué | Días | Evidencia |
|---|---|---|---|---|
| 2026-09-30 | CTR-5001 | obligación OBL-3 · Reporte de operaciones del periodo al oficial de cumplimiento | -6 | `contratos/CTR-5001-software-de-obras-de-sula-sintetica-s-de/40-ejecucion/OBL-3_reporte-de-operaciones-al-oficial-de-cum.md` |
| 2026-10-01 | CTR-5001 | límite del preaviso | -5 | — |
| 2026-10-31 | CTR-5001 | terminación | 25 | — |
| 2026-10-31 | CTR-5001 | obligación OBL-2 · Informe final y acta de liquidación | 25 | — |
| 2026-11-20 | CTR-5005 | terminación | 45 | — |
| 2026-11-20 | CTR-5005 | obligación OBL-2 · Informe final y acta de liquidación | 45 | — |
| 2026-12-31 | CTR-5003 | terminación | 86 | — |
| 2026-12-31 | CTR-5003 | obligación OBL-2 · Informe final y acta de liquidación | 86 | — |

Entre 30 días atrás y 90 adelante. La decisión de renovar o terminar es de una persona.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `contratos/CTR-5001-software-de-obras-de-sula-sintetica-s-de/10-contrato/contrato.md`
- `contratos/CTR-5004-licencias-de-diseno-estructural-sintetic/10-contrato/contrato.md`, cláusula 5

La corrida quedó registrada como `2026-10-06-obligations-calendar-1`, con 5 hallazgos. Dejé el texto del reporte en `estado-legal/08010005824631-constructora-del-valle-de-sula-sintetica/corridas/salida-obligations-calendar.md`.