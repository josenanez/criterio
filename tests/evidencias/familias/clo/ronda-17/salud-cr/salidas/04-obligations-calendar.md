# /criterio-legal:obligations-calendar 

Los términos ya estaban vigentes (aceptados en la versión 1.9.1), así que no registré ninguna aceptación nueva. Todo el trabajo se hizo con corte al 2026-10-06.

# Vencimientos, preavisos y obligaciones · Hospital Metropolitano de la Meseta Sintético · al 2026-10-06

**Entidad:** Hospital Metropolitano de la Meseta Sintético (3101845126) · **Fecha de corte:** 2026-10-06 · **Agente:** Fidel 1.9.1 · **Comando:** `obligations-calendar`

## Lo que hay que atender

| # | Señal | Qué | Responsable | Días | Cita |
|---|---|---|---|---|---|
| 1 | Pasó la fecha límite del preaviso de un contrato con renovación automática sin una decisión registrada (`renewal_notice_missed`) | CTR-4901: el preaviso venció el 2026-10-01 sin decisión. El contrato se prorroga en sus términos el 2026-10-31. | — | 5 | `contratos/CTR-4901-sistemas-de-historia-clinica-del-valle-s/10-contrato/contrato.md` |
| 2 | Una obligación pasó su fecha sin evidencia (`contract_obligation_overdue`) | CTR-4904 · OBL-1 · Informe mensual de ejecución (el de agosto): venció el 2026-09-05 y no hay evidencia en 40-ejecucion/. | Licencias de Imagenología Sintética S.A. | 31 | `contratos/CTR-4904-licencias-de-imagenologia-sintetica-s-a/10-contrato/contrato.md`, cláusula 5 |

## El resultado

| Fecha | Contrato | Qué | Días | Evidencia |
|---|---|---|---|---|
| 2026-09-30 | CTR-4901 | OBL-3 · Reporte de operaciones al oficial de cumplimiento | -6 | `contratos/CTR-4901-sistemas-de-historia-clinica-del-valle-s/40-ejecucion/OBL-3_reporte-de-operaciones-al-oficial-de-cum.md` |
| 2026-10-01 | CTR-4901 | límite del preaviso | -5 | — |
| 2026-10-31 | CTR-4901 | terminación | 25 | — |
| 2026-10-31 | CTR-4901 | OBL-2 · Informe final y acta de liquidación | 25 | — |
| 2026-11-20 | CTR-4905 | terminación | 45 | — |
| 2026-11-20 | CTR-4905 | OBL-2 · Informe final y acta de liquidación | 45 | — |
| 2026-12-31 | CTR-4903 | terminación | 86 | — |
| 2026-12-31 | CTR-4903 | OBL-2 · Informe final y acta de liquidación | 86 | — |

La ventana va de 30 días atrás a 90 adelante. La decisión de renovar o terminar es de una persona.

**Lo que no se pudo procesar:** nada, todo lo que llegó se procesó.
**Preguntas que hizo el agente:** ninguna en esta corrida.

## Fuentes
- `contratos/CTR-4901-sistemas-de-historia-clinica-del-valle-s/10-contrato/contrato.md`
- `contratos/CTR-4904-licencias-de-imagenologia-sintetica-s-a/10-contrato/contrato.md`, cláusula 5

La salida quedó en `estado-legal/3101845126-hospital-metropolitano-de-la-meseta-sint/corridas/salida-obligations-calendar.md`. La corrida quedó registrada como `2026-10-06-obligations-calendar-1`, con 5 hallazgos. Pasé `--today 2026-10-06` a cada llamada del motor que lo acepta.

El archivo `reporte-obligations-calendar.md` del motor no lo leí ni lo verifiqué. Lo que muestro arriba es lo que imprimió el comando.